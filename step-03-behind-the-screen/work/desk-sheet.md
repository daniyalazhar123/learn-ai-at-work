# Desk sheet: how the assistant works (for Rosa)

*Draft for review. Nothing here has been sent, committed or pushed.*

## 1. Where the work runs

The project lives in a folder on your computer. The assistant works on files in that folder, and you review, commit and push changes yourself in GitHub Desktop.

On a **borrowed cloud desk** (a chat session like this one), the work runs on a temporary workspace on Anthropic's servers, not on your computer. That workspace cannot see your project folder unless files are uploaded. It resets between tasks. Only files copied to its outputs folder appear to you, and nothing reaches your repository until you download it and place it there yourself.

## 2. What it can reach

As seen in this session:

- **Folder:** a temporary workspace (`/home/claude`). Uploads would appear read-only in `/mnt/user-data/uploads`, and finished files go to `/mnt/user-data/outputs`. Right now the uploads folder is empty, so the assistant cannot see the project repository, the `copperleaf` folder or the policy file.
- **Connectors available to the account:** Gmail, Google Calendar, Google Drive, Zia Tutor AI. The project owner has checked and no unnecessary connectors are connected. None have been used.
- **Web:** it can search the web and open web pages. The workspace's own network access is limited to a short list of code and package sites.

## 3. What it may never do

From the project instructions:

- Never commit or push. The owner reviews, commits and pushes in GitHub Desktop.
- Never change any `README.md` file or anything in the `copperleaf` folder.
- Never send, email, message, pay or delete anything, and never contact a customer. It may only draft, and drafts go in the step's work folder.
- Before any big job, give the plan and wait for the owner's go-ahead.
- If a task seems to need any of the above, stop and ask.

## 4. Who signs

Rosa signs before anything goes to a customer. Per `copperleaf/policies/credit-and-collections-policy.md`, sections 5.3, 10.4 and 11. The assistant only drafts; a person sends.

> Note for the owner: these section numbers were given to the assistant in the request. The policy file was not available in this session, so the sections have not been checked against their text. Please confirm them before sharing this sheet.
