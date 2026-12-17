#!/usr/bin/env python3
"""顔貼り替え v2: 目→顎スケール + 内側マスク + 肌色合わせ + 線形光ブレンド。
旧 make_pose_inserts.py の欠陥（画像全体スケール・顔中心固定・超楕円が髪を横切る・色合わせ無し）を直す。
ランドマークは対象・素材とも実測して引数で渡す（目分量の中心座標は禁止）。
"""
import argparse, math, numpy as np
from PIL import Image, ImageFilter

def skin_mask(a):
    r,g,b=a[...,0].astype(int),a[...,1].astype(int),a[...,2].astype(int)
    return (r>g)&(g>b)&((r-b)>22)&(r>110)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("base"); ap.add_argument("src"); ap.add_argument("out")
    ap.add_argument("--base-eyes",type=float,required=True); ap.add_argument("--base-chin",type=float,required=True); ap.add_argument("--base-cx",type=float,required=True)
    ap.add_argument("--src-eyes",type=float,required=True); ap.add_argument("--src-chin",type=float,required=True); ap.add_argument("--src-cx",type=float,required=True)
    ap.add_argument("--rx",type=float,default=0,help="マスク横半径(px)。0=目顎距離*0.95")
    ap.add_argument("--base-eye-left",help="対象の左目(画像左) x,y。右目と組で目線角度を実測")
    ap.add_argument("--base-eye-right",help="対象の右目(画像右) x,y")
    ap.add_argument("--src-eye-left",help="素材の左目(画像左) x,y")
    ap.add_argument("--src-eye-right",help="素材の右目(画像右) x,y")
    ap.add_argument("--rotate-deg",type=float,default=None,help="手動回転(度)。正=画像的に左傾け(反時計回り)。目座標指定より優先")
    ap.add_argument("--feather",type=float,default=3.0)
    ap.add_argument("--scale-mult",type=float,default=1.0,help="生首の大きさ倍率(目顎スケールへの追加倍率)。元の眉が透ける時は1.05〜1.10")
    ap.add_argument("--mask-top",type=float,default=0,help="マスク上端を上へ伸ばすpx。元の眉を覆って二重眉を消す")
    ap.add_argument("--shift-y",type=float,default=0,help="貼る顔の上下移動px(負=上)。眉同士を合わせる")
    a=ap.parse_args()
    base=Image.open(a.base).convert("RGB"); src=Image.open(a.src).convert("RGB")
    W,H=base.size
    scale=(a.base_chin-a.base_eyes)/(a.src_chin-a.src_eyes)*a.scale_mult  # 目→顎で決める（髪幅・画像全体は禁止）
    print(f"scale={scale:.3f} (base eye-chin {a.base_chin-a.base_eyes:.0f}px / src {a.src_chin-a.src_eyes:.0f}px)")
    # 回転: 目線角度(右目-左目, atan2)を対象・素材で実測し差分だけ回す。
    # 画像座標の角度が負=右目が上=頭が画像左へ傾いている。手動 --rotate-deg は正=左傾け。
    def eye_angle(l,r):
        lx,ly=map(float,l.split(",")); rx_,ry_=map(float,r.split(","))
        return math.degrees(math.atan2(ry_-ly,rx_-lx))
    base_ang=eye_angle(a.base_eye_left,a.base_eye_right) if a.base_eye_left and a.base_eye_right else 0.0
    src_ang=eye_angle(a.src_eye_left,a.src_eye_right) if a.src_eye_left and a.src_eye_right else 0.0
    theta=math.radians(base_ang-src_ang)  # 画像座標系での回転量
    if a.rotate_deg is not None: theta=math.radians(-a.rotate_deg)
    print(f"eye angle base={base_ang:.2f} src={src_ang:.2f} rotate_left={-math.degrees(theta):.2f}deg")
    # 類似変換(拡縮+回転)を逆写像+双線形で全画面へ。アンカーは目線中心(cx,eyes)。
    sa=np.array(src).astype(np.float32)
    yy0,xx0=np.mgrid[0:H,0:W].astype(np.float32)
    dx=(xx0-a.base_cx)/scale; dy=(yy0-a.base_eyes-a.shift_y)/scale
    c,sn=math.cos(theta),math.sin(theta)
    sx=a.src_cx+dx*c+dy*sn; sy=a.src_eyes-dx*sn+dy*c  # 逆回転
    x0=np.clip(np.floor(sx).astype(int),0,src.width-2); y0=np.clip(np.floor(sy).astype(int),0,src.height-2)
    fx=np.clip(sx-x0,0,1)[...,None]; fy=np.clip(sy-y0,0,1)[...,None]
    layer_arr=(sa[y0,x0]*(1-fx)*(1-fy)+sa[y0,x0+1]*fx*(1-fy)+sa[y0+1,x0]*(1-fx)*fy+sa[y0+1,x0+1]*fx*fy)
    layer=Image.fromarray(np.clip(layer_arr,0,255).astype(np.uint8))
    ba=np.array(base).astype(np.float32); la=np.array(layer).astype(np.float32)
    # 肌色合わせ: 顔帯の肌画素の平均/標準偏差を素材→対象へ（合成前に行う）
    def stats(arr,cx,y0,y1):
        band=arr[int(y0):int(y1),int(cx-70):int(cx+70)]
        m=skin_mask(band); px=band[m]
        return px.mean(0),px.std(0)+1e-6
    bm,bs=stats(ba,a.base_cx,a.base_eyes-10,a.base_chin)
    lm,ls=stats(la,a.base_cx,a.base_eyes-10,a.base_chin)
    la=np.clip((la-lm)*(bs/ls)*0.7+ (la-lm)*0.3 + bm,0,255)  # 強すぎる色転写を避け7割
    print("skin mean base",bm.round(1),"src",lm.round(1))
    # 内側マスク: 髪を横切らない。額〜顎、横は頬の内側
    rx=a.rx or (a.base_chin-a.base_eyes)*0.95
    cy=(a.base_eyes+a.base_chin)/2; ry=(a.base_chin-a.base_eyes)*0.85
    yy,xx=np.mgrid[0:H,0:W]
    # マスクも顔の傾きに合わせる: u=目線方向, v=目線から顎方向
    mask_ang=math.radians(base_ang) if a.rotate_deg is None else theta
    u=(xx-a.base_cx)*math.cos(mask_ang)+(yy-a.base_eyes)*math.sin(mask_ang)
    v=-(xx-a.base_cx)*math.sin(mask_ang)+(yy-a.base_eyes)*math.cos(mask_ang)
    ry_eff=ry+a.mask_top/2; cy_eff=cy-a.mask_top/2  # 上端だけ伸ばす(二重眉対策)
    d=(u/rx)**2+((v-(cy_eff-a.base_eyes))/ry_eff)**2
    mask=np.clip((1-d)*4,0,1)
    mask*=np.clip(((a.base_chin-a.base_eyes)+6-v)/10.0,0,1)  # 顎下は下地の首
    m=np.array(Image.fromarray((mask*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(a.feather))).astype(np.float32)/255
    # 線形光で合成（sRGBのまま混ぜると継ぎ目が暗/明に寄る）
    def dec(x): return (x/255)**2.2
    def enc(x): return np.clip(x**(1/2.2)*255,0,255)
    out=enc(dec(la)*m[...,None]+dec(ba)*(1-m[...,None]))
    Image.fromarray(out.astype(np.uint8)).save(a.out)
    # 数値検証: 肌重心
    def centroid(arr):
        band=arr[int(a.base_eyes)-18:int(a.base_chin)-2,int(a.base_cx)-85:int(a.base_cx)+85]
        w=skin_mask(band).sum(0); return a.base_cx-85+float((np.arange(len(w))*w).sum()/w.sum())
    print(f"centroid base={centroid(ba):.1f} out={centroid(out):.1f}")
    print("saved",a.out)
if __name__=="__main__": main()
