# Remote Service Deployment

## Map the routes first

- Read the local operating notes and any prior deployment record before moving files or asking the user to run anything.

- Identify the file placement route, the command execution route, and the service verification route separately. Do not assume that one route implies the others.

- Prove each available route with a harmless read, such as listing the destination or requesting a known health endpoint, before starting a large transfer.

- Record host-specific paths, commands, ports, and verification results in the local operating notes after they are proven. Keep credentials and other secrets out of those notes.

- When no execution route is available, prepare the complete deployment bundle first and reduce the user action to one exact command with its working directory stated.

## Package for safe placement

- Compare any local copy of an existing service definition with the version known to be running. Treat an unreadable or differing base definition as unsafe to overwrite.

- Put a new service in a separate Docker Compose overlay when the base definition cannot be read or safely replaced. Preserve the working services and make rollback a matter of omitting the overlay.

- Include the base Compose file explicitly whenever an overlay is named with `-f`, because naming files disables automatic loading of the default file. Put profiles and other Compose options before the `up` subcommand.

- Externalise settings that are likely to change, such as model choices, reference assets, captions, seeds, prompts, dictionaries, and reading tables, into configuration or request data read at runtime. Keep those choices out of code and container images where the service design permits.

- Validate external configuration before deployment and define a clear fallback or error for missing values. A configuration change should not silently select a different model, voice, or behaviour.

- Include a manifest with file sizes and hashes for large or multi-file transfers. Verify the placed files through the placement route before asking for a restart or rebuild.

## Deploy and verify

- Run a configuration check through the execution route when one exists. When the user must run the command, give the complete command once rather than a sequence of exploratory variants.

- Verify every affected service port after startup, not only the new or changed service. Distinguish file placement, process startup, model loading, and a successful representative request.

- When a restart is unavoidable, state exactly which running code or image makes it necessary. Bundle all pending code and configuration changes into that restart instead of discovering another restart requirement afterward.

- Update the local operating notes with the final startup command, placement route, external configuration locations, verified ports, and any restart still required. Mark unverified steps as unverified.

## Recover without rediscovery

- Classify a failure as placement, Compose configuration, process startup, model loading, network reachability, or request handling before changing anything.

- Preserve the previously working services while diagnosing the new one. Prefer removing or correcting the overlay to editing an unread base definition under pressure.

- Retry a transient private-network proxy failure after a short wait before redesigning the deployment. Derive any rotating proxy credential fresh in the same shell call and never store it in notes or scripts.

- Stop and report when the next step needs access or approval that is not available. Say what has been placed, what has been verified, and the single action still needed.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Use a direct shell route when the user has deliberately provided one, because it allows configuration checks, startup, logs, and rollback without repeated manual commands.

- Use a maintained API or MCP server when the service already exposes the needed operations, because that avoids file placement and process management entirely.

- Ask the user to run one prepared script when several host-side steps are unavoidable, because a reviewed script is safer and easier to repeat than a chain of ad hoc commands.
