# Marker Alert

A phone web app that alerts you when you drive near a New York State historic marker and shows the marker's text on a card. The data is the "All Markers" sheet from your Roadside Revolution workbook (820 markers in 11 counties), combined with HMdb (Historical Marker Database) exports for the Capital District, Albany Metro, Adirondacks & North Country, Upstate New York, and New England regions. 461 of your markers were matched to HMdb by name and town and now use HMdb's GPS coordinates. HMdb's other markers were added too: 11,494 across 53 upstate New York counties and 11,172 from the New England region (all six states). Their cards link to HMdb for the full text.

## Put it on your phone (about 5 minutes)

Phone browsers only allow GPS on a secure (https) website, so the folder has to be hosted. Both of these are free:

**Netlify Drop (easiest)**
1. On a computer, go to app.netlify.com/drop.
2. Drag the whole `marker-alert` folder onto the page.
3. Open the https link it gives you on your phone.

**GitHub Pages**
1. Make a new repository and upload these files.
2. Go to Settings → Pages → Deploy from branch → main.
3. Open `https://<your-username>.github.io/<repo>/` on your phone.

Then install it:
- **iPhone (Safari):** tap Share → Add to Home Screen. Open it from the Home Screen icon. On iPhone, notifications only work this way.
- **Android (Chrome):** tap ⋮ → Install app.

Allow Location and Notifications when it asks.

## Using it
- **Tracking on/off:** the big yellow button. While it's on, you get a banner, a chime and a phone notification near a marker. Tap any of them to open the marker's card.
- **I just passed a marker:** works with tracking off. It gets your GPS position once and lists the closest markers. If a marker with an exact location is within about 600 m, its card opens straight away.
- **Map:** shows every marker on a street map. Solid dots are markers with exact locations. Faded dots with dashed outlines are approximate: they're arranged in a small circle around their town's center, since the exact spot isn't known. Red means a Revolution marker. Tap any of them to open its card. A blue dot shows where you are, and "Follow me" keeps the map centered on you while you drive. The map needs a data connection; everything else works offline.
- **Save a marker's spot:** standing at a marker, open its card and tap **I'm at this marker: save this spot**. The app takes a precise GPS reading and uses it from then on, so you're alerted right at that sign. Saved spots and your category picks are stored on your phone. To add them to the app for good, go to **Settings → Share my changes** and send the file to Claude.
- **Categories:** the buttons at the top of the Map and Search tabs filter by Revolution, French & Indian War, Pre-Revolution, Post-Revolution, Civil War, WWI, WWII, Interesting events, Churches, Local & family history, Nature, Town & city history, Erie Canal, Memorials & monuments, and Transportation. You can pick more than one, and your choice also applies to Nearby. Turn on **Settings → Only alert for the categories I've picked** to limit alerts too. Categories are assigned automatically from dates and keywords in each marker's text, so a few will be off. HMdb markers only have a title, so most of them are Uncategorized.
- **Sort uncategorized markers:** a swipe game in the Search tab. Each card is a marker the app couldn't categorize: tap one or more categories and swipe right (or tap Save), or swipe left to skip. Your own markers come first, then HMdb markers nearest you. You can also change any marker's category with **Change** on its card.
- **Check my categories:** the second button in the Search tab. It shows markers the app sorted automatically, with its guess highlighted. Swipe right if it's correct, or tap to fix it first. It follows the category buttons, so pick Revolution first to check only Revolution markers. Checked markers count as your picks and are included in **Share my changes**.
- **Search:** search by name, text, road or town. You can filter by county or show Revolution markers only.

## Things to know
- **Some locations are still approximate.** 473 of your 820 markers have exact coordinates. The other 347 are placed at the center of their town, because no confident match was found on HMdb. For those, the app alerts you when you enter the town ("Entering Ballston: 12 markers") instead of at each sign. Add real latitude/longitude to the workbook and the app will alert at those signs too.
- **Keep the app open while driving.** Web apps lose GPS when the screen locks or you switch to another app. "Keep screen on" (in Settings) stops the screen from locking. Alerts with the phone in your pocket would need a native iOS or Android app.
- **Updating the data:** replace `markers.json` and upload the folder again.
