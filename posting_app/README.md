# Posting app

Our own app for posting finished videos to YouTube and Facebook. It runs on your
Windows computer and talks straight to Google and Meta. No posting company sits in
between, there is no subscription, and nothing is posted until you press **Post** and
confirm.

## Start it

1. Open the `posting_app` folder and double-click **start.bat**. The first time, it may
   offer to install Python (free). Say yes.
2. A page opens in your browser. Keep the black window open while you use it.

Put videos in the **Videos to post** folder. A `.json` file with the same name fills in
the text: `{"title": "...", "description": "...", "channel": "Don't Panic, Kevin"}`. Add
`"publish_at": "2027-01-03T09:00"` (this computer's time) to fill in when it goes public,
and `"realistic_ai": true` to tick YouTube's AI question. **Schedule every video that has a
time** then lists them all and sends them after one confirmation.

## Connect YouTube (about 10 minutes)

1. Sign in to Google with the account that owns the channel.
2. Open [YouTube Data API v3](https://console.cloud.google.com/apis/library/youtube.googleapis.com).
   If it asks, create a project called `Our posting app`. Press **Enable**.
3. Open [the Personal page](https://console.cloud.google.com/auth/overview/personal), check
   that `Our posting app` is the chosen project, and pick **Desktop app** if it asks for
   a type. Create the client.
4. Download the key file, or copy the client ID and secret. Google shows the secret only once.
5. In the posting app, open **Connect a YouTube channel**, add the key, then press
   **Connect a YouTube channel**. Pick the channel and tick both permissions.
6. Under **Connected accounts**, choose whether the channel is made for kids.

Repeat step 5 for a second channel. If that channel is on a different Google account,
repeat everything while signed in to that account.

If Google shows `client_user_mismatch`, Personal mode does not accept that sign-in. Make a
new project with the **External** type instead, and publish it to production, because
sign-ins in **Testing** stop working after 7 days.

## Connect Facebook (about 20 minutes)

You need a Facebook **Page**, because Meta does not let apps post to personal profiles.

1. Open [Meta for Developers](https://developers.facebook.com/apps) and press **Create app**.
2. Choose the use case **Manage everything on your Page**.
3. Customize that use case and add `pages_show_list`, `pages_read_engagement` and
   `pages_manage_posts`.
4. In the app's basic settings, add an icon, and use the address of
   [PRIVACY.md](PRIVACY.md) for both the privacy policy and data deletion. Copy the
   **App ID** and **App secret**.
5. Press **Publish**. Until the app is published, only you can see what it posts.
6. Open the [Graph API Explorer](https://developers.facebook.com/tools/explorer), choose
   your app, choose a **User** token, add the three permissions and generate the token.
7. In the posting app, open **Connect a Facebook Page** and paste all three values. Do it
   soon, because that token lasts only an hour or two.

Meta's access rules say an app used only by people with a role on it does not need App
Review. If Meta still asks for it, stop there and check before sending anything.

## Snapchat

Not included. Snapchat's
[posting connection](https://developers.snap.com/api/marketing-api/Public-Profile-API/GetStarted)
only works for apps that Snapchat has approved, so it cannot be built and tested before that.

## Good to know

- **Scheduling:** upload many at once and choose a time for each. YouTube and Facebook
  publish them by themselves, even when this computer is off.
- **Limits:** YouTube allows 100 uploads a day per project. Facebook allows 30 posts a day
  per Page, and Reels must be 3 to 90 seconds.
- **No doubles:** the same video cannot go to the same account twice. If the internet drops
  at the wrong moment, the app says **Please check** and does not guess.
- **Your keys:** kept in `%LOCALAPPDATA%\PostingApp`, encrypted by Windows for your user
  account. On other systems they are only protected by file permissions. Never send them in a chat.
- **Cut the connection:** Disconnect removes a key from this computer. To cancel it
  completely, also remove the app in your
  [Google](https://myaccount.google.com/permissions) or
  [Facebook](https://www.facebook.com/settings?tab=business_tools) settings.
