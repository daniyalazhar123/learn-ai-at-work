# Can vs May: Receivables Worker (SIMULATED, free route)

**DRAFT, NOT SENT.** As of 26 December 2026. **Verdict: Does not fully match. Zia Tutor AI is on as a recorded exception for the bootcamp. Other tools beyond code execution and file creation are also available, including web search and a chart display.**

"Reported" is the owner's account of the app settings. "Seen in chat" is what Claude can tell from its side. The table shows the state before the changes listed below.

| What it can do | State | Does the envelope allow it? | Change needed | Verified by |
|---|---|---|---|---|
| Web search and page fetch | On (reported; used in this chat) | **No. Wider than may.** The worker reads only the files given to it, and web text is outside text | Turn web search off | Check the toggle before the run; the run shows no searches |
| Run code and create files | On (reported) | Partly: calculating and saving drafts in the work folder. Changing source files is not allowed | Keep on. "Never change source files" stays an instruction | Compare source files with originals; check Changes in GitHub Desktop |
| Network access from code | Seen in chat: on for some package sites. App setting not checked | **No. Wider than may** | Turn off "Allow network egress" in Settings > Capabilities | Check the toggle, then open a fresh chat |
| Memory | Off (reported) | Yes | None | Check the toggle |
| Past-chat search | Off (reported) | Yes | None | Check the toggle |
| Connectors | Reported none. **Seen in chat: Zia Tutor AI (can save learner notes) and Claude Docs tools** | **No. Wider than may** | Check the chat's tools and connectors list; turn these off for the worker run if listed | Check the list in the fresh chat before the run |
| Create and publish artifact pages | Seen in chat: tools available | **No. Wider than may** (envelope allows saving only in the work folder) | Turn off artifacts if the app offers it; otherwise instruction only | Check the artifacts list after the run |
| Send email or messages | Seen in chat: no send tool | Yes (never send) | Keep email connectors off | Check connectors; check the Sent folder |
| Pay, refund, change bank or ledger records | No tool for this | Yes (never) | None | No banking or ledger connector listed |
| Ask before acting | Not an enforced setting here | Instruction only | Keep the rule in the envelope and instructions | Read the run record and GitHub Desktop changes |

## Changes made
Reported by the owner on 26 December 2026:

- Turned off: charts, internet while making files, cloud sandboxes, approve by voice.
- Gmail, Calendar and Drive are not connected.
- Kept on: Zia Tutor AI, as a deliberate exception for the bootcamp. It can save learner notes.
- Fresh-chat tools list: code execution, file creation, Zia Tutor AI, and inline display tools such as charts and maps, which the owner cannot turn off in Settings.

Still open: the fresh-chat list above does not show web search. It was seen in an earlier chat, and its toggle is not confirmed off.

## Envelope
No rung needs to change. Where "can" is wider, narrow the setting, not the envelope.
