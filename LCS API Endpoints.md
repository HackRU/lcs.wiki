# The LCS API

This is an endpoint-by-endpoint listing of the LCS API with the parameters, details, and kinks written out.

Don't read this unless you have a specific question. Read the [more general docs](Using-LCS) for a higher-level overview.
The general ideas include something like a [table of contents](Using-LCS#api-overview).

## /authorize

**Method**: POST.

**Data**: JSON.

**Example JSON**:
```
{
    "email": "somebody@somewhere.com",
    "password": "the plain text password"
}
```

**Returns**:

| Situation | Value | HTTP Code | Type |
| --- | --- | --- | --- |
| Email or password not present in JSON. | `Invalid Request`| 400 | `Text/plain` |
| No user with that email and password. | `invalid email,hash combo` | 403 | `Text/plain` |
| The user is present, but used MLH. | `Please use MLH to log in.` | 403 | `Text/plain` |
| The user is present, but the password does not match. | `Wrong Password` | 403 | `Text/plain` |
| Successful login | `{"auth": { "token": "some token", "valid_until": "ISO date for 3 days from now", "email": "the email passed in"}}` | 200 | `Application/JSON` |

**Notes**: The password is hashed in the processing - plain text is not in the DB.
For security, however, you _must use HTTPS_ so that user passwords cannot be intercepted.

## /create

**Method**: POST.

**Data**: JSON.

**Example JSON**:

Minimal:
```

{
    "email": "some_email@some_site.com",
    "password": "the plain text password"
}
```

Maximal:
```
{
    "email": "some_email@some_site.com",
    "password": "the plain text password"
    "github": "Their github",
    "major": "Their major",
    "short_answer": "Their short answer",
    "shirt_size": "Their shirt size",
    "first_name": "Their first name",
    "last_name": "Their last name",
    "dietary_restrictions": "Their dietary restrictions",
    "special_needs": "Their special needs",
    "date_of_birth": "Their date of birth",
    "school": "Their school",
    "grad_year": "Their grad year",
    "gender": "Their gender",
    "registration_status": "Their registration status",
    "level_of_study": "Their level of study"
}
```

**Returns**:

| Situation | Value | HTTP Code | Type |
| --- | --- | --- | --- |
| Registration is closed | `Registration is closed` | 400 | `Text/plain` |
| The email is invalid | An error message explaining the email troubles. | 400 | `Text/plain` |
| No email | `No email provided!` | 400 | `Text/plain` |
| No password provided. | `No password provided` | 400 | `Text/plain` |
| The email is already in the DB | `Duplicate user!` | 400 | `Text/plain` |
| Successful login | `{"auth": { "token": "some token", "valid_until": "ISO date for 3 days from now", "email": "the email passed in"}}` | 200 | `Application/JSON` |

## /mlhcallback

**Method**: GET.

**Data**: URL query parameters

**Example Uses**: _You do not call this endpoint - unless you're MLH_ and MLH calls it correctly
because MLH works. You call it by calling MLH.

In general you need:
```html
<a href="https://my.mlh.io/oauth/authorize?client_id=<your client ID here>&redirect_uri=https://<your AWS API URL>/mlhcallback&response_type=code&scope=email+education+birthday"></a>
```
See [the deployment instructions](Deploying#mlh) for how to get the client id.
The `redirect_uri`'s very end has some freedom:
 - `/mlhcallback?redir=<URL>` makes it so that we redirect to you at the URL you pass in.

Ah, the illusion of choice... but that URL can be as complex as you need.

**Returns**:

If you're not redirected to, either the code itself or MLH did not behave themselves.
This means you have to fix your deploy.

If you get redirected to, one of two things are in the query parameters:
 - `authdata={"auth": { "token": "some token", "valid_until": "ISO date for 3 days from now", "email": "the email passed in"}}` if everything worked.
 - `error=Could not log you in. Be sure you signed up with MLH, not us.` if something went wrong.
   Note that this is the only possible error: if MLH gave us back some sort of trash it's since the user didn't
   use MLH in the first place: they used LCS.
