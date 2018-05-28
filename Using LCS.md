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

## General User Flow

In general, users will go through the following flow:
 - Log in
 - Read information
 - Respond
 - Leave

Depending on when they left, they may have a valid session token and not need to login.

Hence, in terms of endpoints, the API would be invoked as:
1. /authorize (or /validate if you're checking a token)
  - Now you save the session token if you got a new one.
1. /read
1. /update (may be)

Note that leaving does not require an API call - the session will just expire.

### MLH Log in

MLH log in is an external source, so we do not have control over certain details.
If you want to let people log in through MLH through LCS you need the following HTML:
```html
<a href="https://my.mlh.io/oauth/authorize?client_id=<your client ID here>&redirect_uri=https://<your AWS API URL>/mlhcallback&response_type=code&scope=email+education+birthday"></a>
```

See the MLH callback docs for more - you'll need to handle certain details with redirecting.

A log in will handle the call to /mlhcallback for you and you'll be returned to with a session token in the URL.
This is susceptible, we know, so please read the docs for more about this.
