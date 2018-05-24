# How to Use the LCS API

The LCS API presents itself, initially, as a user authentication
system. So first and foremost, it is that. This means you can:
 - Create users
 - Log in users for a session.
 - Have sessions carry on over time (there's a session token system)
 - Update users
 - Read user information and aggregate it.

In addition to the above features, there are a few extra things:
 - An emailing system
   - This is not _essential_ but is really handy to support users forgetting their passwords.
     This deployment includes it, so it'll be documented. See [the deployment stuff](Deploying) for more.
 - Log in with MyMLH.
 - QR codes.
 - Announcement endpoints.
