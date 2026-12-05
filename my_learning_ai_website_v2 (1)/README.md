# My Learning AI — hosted website starter

A private, single-owner web app for teaching an AI from uploaded videos, audio, PDFs, Word documents, images, transcripts, pasted lessons, public YouTube videos and public webpages. It saves learning notes to a cloud database and uses those notes and relevant saved skills in later chats.

## What it does

- Private password-protected website.
- Upload a video/audio/image or document and ask Gemini to study it.
- Submit a public YouTube video URL for video and audio understanding. Private and unlisted YouTube videos are not supported.
- Submit a public HTTPS webpage URL for page learning through Gemini URL Context.
- Paste notes or a transcript directly.
- Generate structured study notes, examples, procedures and practice questions.
- Store lessons and skills in Supabase so they persist independently of the web server.
- Chat with the AI using relevant saved lessons as retrieved context.
- Delete lessons and skills from the website.

## Important boundaries

This is a first version, not an AI that changes its own neural-network weights. Its lasting learning is a curated cloud knowledge library: it analyzes lessons, saves notes, retrieves relevant knowledge, and reuses it in later chats. It does not continuously watch websites or streams in the background. Video and audio analysis depends on the Gemini API and current file/model limits. The app currently limits each upload to 50 MB; short clips are a good starting point. Public YouTube URL analysis is a preview feature and subject to provider limits and change.

The AI can be wrong. Review its notes against the original lesson before treating a procedure as reliable. Do not give it unrestricted control of accounts, money, devices, or the computer. Only save procedures that you have checked and are safe to practice.

## Accounts and cost / privacy

This version uses three cloud services:

1. **Render** hosts the website. Its free web service may sleep when idle. The database is separate, so saved knowledge does not depend on the web server's local disk.
2. **Supabase** stores lessons and saved skills. Create a project and use its SQL Editor to run `schema.sql`.
3. **Google Gemini API** studies uploaded lessons and answers questions. API quotas, model availability, and prices can change. Check Google's current pricing before using it heavily. Gemini's free tier currently says submitted content may be used to improve Google's products; do not upload personal, private, confidential, schoolmate, or sensitive information on that tier. A paid tier has different data-use terms and may incur costs.

Because creating cloud accounts, API credentials, or paid services can involve age and billing rules, ask a parent or guardian to help create and manage the accounts. Never paste API keys or passwords into a chat, public GitHub repository, or the website's browser code.

## Deploy to Render

You will need a GitHub repository and accounts for Render, Supabase and Google AI Studio. Keep the repository private.

### 1. Create the Supabase database

1. Create a Supabase project.
2. Open **SQL Editor**.
3. Paste the complete contents of `schema.sql` and run it.
4. In **Project Settings → API Keys**, copy the Project URL and create/copy a **Secret key** (`sb_secret_...`). Keep it secret. It bypasses row-level security and must only be stored in Render's private environment settings. The code also supports the older `service_role` key for compatibility, but Supabase recommends the newer secret key.

### 2. Get a Gemini API key

1. Open Google AI Studio and create an API key.
2. Keep the key private. Do not put it in this repository or in a browser-side JavaScript file.
3. The default model is `gemini-3.8-flash`. Check current model availability, video/URL feature limits and quotas in your account. You can change `GEMINI_MODEL` in Render if needed.

### 3. Put this project in a private GitHub repository

1. Create a new **private** repository on GitHub.
2. Upload the files and folders from this project to the repository's root. Keep the `templates` folder.
3. Do not upload any `.env` files or API keys.

### 4. Deploy on Render

1. Create a Render account and choose **New → Blueprint** (or connect the private GitHub repo as a Web Service).
2. Select this repository. Render reads `render.yaml` and prepares the Python web service.
3. For the environment values marked as secret/unsynced, enter:
   - `APP_PASSWORD`: choose a long, unique password for the website.
   - `GEMINI_API_KEY`: your Gemini API key.
   - `SUPABASE_URL`: your Supabase project URL.
   - `SUPABASE_SECRET_KEY`: your Supabase Secret key (`sb_secret_...`).
4. Deploy. Render provides an `onrender.com` website address. Open it and sign in with your `APP_PASSWORD`.

If Render does not offer Blueprint deployment for your account, create a Web Service from the repository and use:

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app --workers 1 --threads 4 --timeout 240`
- Add the environment variables listed above manually.

## Link learning notes

- YouTube links must point to public videos. The Gemini API currently documents YouTube URL input as a preview feature; private and unlisted videos are not accepted.
- Webpage links must use HTTPS and be publicly accessible. Pages behind a login or paywall may not be readable.
- The app validates URL host format and rejects local/private IP targets before asking the provider to retrieve the content.

## Checks

The website is hosted on Render; you do not need to run it on your computer. The URL safety tests use only Python standard-library modules and can be run with `python -m unittest discover -s tests -v`. Check Python syntax with `python -m py_compile app.py url_safety.py`.

## Troubleshooting

- **Missing Supabase table:** run `schema.sql` in the correct Supabase project's SQL Editor.
- **Database permission error:** verify the project URL and service-role key. Keep RLS enabled and do not create public policies.
- **AI API error:** check the Gemini key, model name, quota and current API availability.
- **Upload too large:** this starter caps each upload at 50 MB. Shorten the clip or lower the file size.
- **Site appears asleep:** a free Render web service can spin down when idle; the next visit may take longer to start.

## Deleting your data

Use the delete button beside any lesson or skill in the website. For a full wipe, delete the rows in the two Supabase tables or delete the project after exporting anything you want to keep.
