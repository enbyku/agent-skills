import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import xsearch

SEARCH_FIXTURE = """
<div class="Tweet_TweetContainer__abc">
  <p class="Tweet_body__xyz">動物運動会 <a href="/realtime/search?p=%23roblox">#<em>roblox</em></a> 面白い</p>
  <time class="Tweet_time__t"><a href="https://x.com/some_user/status/1234567890?utm_source=yjrealtime"
     data-cl-params="_cl_link:twtm;reply:2;retweet:5;like:42">1時間前</a></time>
</div>
<div class="Tweet_TweetContainer__abc">
  <p class="Tweet_body__xyz">重複ブロック</p>
  <time class="Tweet_time__t"><a href="https://x.com/some_user/status/1234567890">1時間前</a></time>
</div>
"""

TRENDS24_FIXTURE = """
<ol class=trend-card__list>
<li><span class=trend-name><a href="https://twitter.com/search?q=%23a" class=trend-link>#あ</a><span class=tweet-count data-count=19873>20K</span></span></li>
<li><span class=trend-name><a href="https://twitter.com/search?q=b" class=trend-link>話題B</a><span class=tweet-count data-count=""></span></span></li>
</ol>
<ol class=trend-card__list>
<li><a href="https://twitter.com/search?q=old">1時間前の話題</a></li>
</ol>
"""

GETDAYTRENDS_FIXTURE = """
<a href="/japan/trend/%23a/">#あ</a><div class="desc"><span class="small text-muted">25.9K tweets</span></div>
<a href="/japan/trend/c/">話題C</a>
"""


class ParseTest(unittest.TestCase):
    def test_search(self):
        posts = xsearch.parse_search(SEARCH_FIXTURE)
        self.assertEqual(len(posts), 1)  # 重複は除く
        p = posts[0]
        self.assertEqual(p["author"], "some_user")
        self.assertEqual(p["likes"], 42)
        self.assertEqual(p["retweets"], 5)
        self.assertIn("#roblox", p["text"])

    def test_trends24(self):
        # 最新リストだけ、投稿数付き
        self.assertEqual(xsearch.parse_trends24(TRENDS24_FIXTURE),
                         [("#あ", 19873), ("話題B", None)])

    def test_getdaytrends(self):
        self.assertEqual(xsearch.parse_getdaytrends(GETDAYTRENDS_FIXTURE),
                         [("#あ", "25.9K"), ("話題C", None)])


if __name__ == "__main__":
    unittest.main()
