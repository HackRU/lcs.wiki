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

This has a few general ideas, not very many details.
This discusses various aspects:
 - [API Overview](#API-Overview) with a TL;DR on the API endpoints.
 - [User Flow](#General-User-Flow) with the endpoints, MLH details, and logging out.
 - [User Privileges](#User-Privileges) outlining the types of users and what they can do.
 - [The User Object](#The-User-Object) explains the fields to be expected in a user. Also notes who can alter and read it.
   There is some detail on more advanced updates (forgotten passwords and promotions) too.
 - [Relevant Mongo docs](#The-Arbitrariness-of-Queries) outlining the queries that can be made.

## API Overview

| Endpoint URL | Use | Docs link |
| --- | --- | --- |
| /authorize | Log in a current user - gets a session token | TBD |
| /create | Create a new user | TBD |
| /mlhcallback | The mlh hook-in so that users can use MLH to log in | TBD |
| /validate | Validate a session token | TBD |
| /update | Update a user | TBD |
| /qr | Get a QR code | TBD |
| /consume | Consume a magic link. Lets users update passwords or promote users | TBD |
| /createmagiclink | Lets a user make a magic link | TBD |
| /dayof-events | Read events at the hackathon | TBD |
| /dayof-slack | Read slack messages at the hackathon | TBD |
| /send-emails | Lets users (mostly administrators) send emails | TBD |
| /read | Can read any user information - depending on privilege | TBD |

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

### Logging out and killing sessions

Basically, lose track of the session token and you'll have logged the user out - unless they stored their token.
The token itself will expire in 48 hours - then the user will be "logged out" unless a new session was started.

Multiple sessions are OK.

## User Privileges

In running the hackathon, we find that users shouldn't be all-powerful: if there is a filtering process, wait-listing, or any case
where a user many not be accepted into the hackathon, it would be useful to have different levels of users, so that organizers can
use the system to maintain it.

Furthermore, it is nice to have a public API: sponsors have been known to ask for such things (non-identifiable information).

Hence, there are 3 LCS users:
 - *Public users*: who can read parts of the API and don't have an account.
 - *Hackers*: who have an account, but cannot make certain decisions.
 - *Organizers*: who can do anything (from an account, mostly) since they probably have the code-monkey that deployed their LCS among them.

The user object, however, tries to be more general and has the following to `role` field denote privilege:
```
{
    "hacker": True,
    "volunteer": False,
    "judge": False,
    "sponsor": False,
    "mentor": False,
    "organizer": False,
    "director": False
}
```

The three categories are split by the following predicates (for endpoints where this information exists):
 - Public: If there is no session token with the request.
 - Hacker: If there is a session token with the request and `role.director == role.organizer == False`.
 - Organizer: If there is a session token with the requestion and `role.director or role.Organizer == True`.

The endpoints' usability varies by the user privilege levels.
Create is a weird endpoint: it elevates public users to hacker users, but has no use-case for those who intend to use LCS as public people in no way affiliated to the hackathon.
So, generally, the below is based on intent when the predicates above are not applicable (otherwise the predicates above are the guidelines implemented in the code).

| Endpoint URL | Public Use | Hacker Use | Organizer Use |
| --- | --- | --- | --- |
| /authorize | No use | Every use - logging in | Every use - logging in |
| /create | No use | Every use - logging in the first time | No use (there's no way to automatically become an admin) |
| /mlhcallback | No use | Every use - logging in | No use for creation, logging in (there's no way to automatically become an admin) |
| /validate | No use | Every use - checking a token | Every use - checking a token |
| /update | No use | Limited use - can update certain own information, [here is a field-by-field guide](#The-User-Object) | Every use - arbitrary personal and DB updates |
| /qr | Every use - to get a QR | Every use - to get a QR | Every use - to get a QR |
| /consume | No use | Every use - can use it to change passwords or gain promotions  | Every use - password changes or promotions (technically promotions are not applicable in LCS, but may be to third party apps) |
| /createmagiclink | No use | Limited use - can create links for forgotten passwords only if they have a non-MLH account | Can create any creatable link (no password recovery for MLH users - that's an MLH problem) |
| /dayof-events | Every use - read events at the hackathon | Every use - read events at the hackathon | Every use - read events at the hackathon |
| /dayof-slack | Every use - read slack messages at the hackathon | Every use - read slack messages at the hackathon | Every use - read slack messages at the hackathon |
| /send-emails | No use | Can send 1 email to themselves | Every use - send emails to a mailing list (either an explicit list or an arbitrary query) with a list of links that can be provided per recipient. |
| /read | Limited use - can aggregate or read non-identifiable information, [here is a field-by-field guide](#The-User-Object).  | Limited use - can read any personal information and any non-identifiable information | Every use - can read or aggregate anything |

## The User Object

"Publicly readable" means that anybody can read it and "self-update allowed" means that the user can update it.

| Field | Type | What? | Publicly readable | Self-update Allowed |
| --- | --- | --- | --- | --- |
| email | `string` (in HTML, `<input type="email">` | The user's email, a UID in the DB. | No | No |
| role | `object` (more like `HashMap<String, Boolean>` if you speak Java) | The user's role ([details above](#User-Privileges)). | Yes | No (see below) |
| votes | `int` | The "votes" that a hacker should be let in to HackRU. | Yes | No |
| password | `string` (always hashed!) | No | No (see below) |
| github | `string` | The user's github handle (optional) | Yes | Yes |
| major | `string` | The user's major (optional) | Yes | Yes |
| short_answer | `string` | The user's short answer  - used for user selection in HackRU | Yes | Yes |
| shirt_size | `string` | The user's shirt size (optional) | Yes | Yes |
| first_name | `string` | The user's first name (optional) | No | Yes |
| last_name | `string` | The user's last name (optional) | No | Yes |
| dietary_restrictions | `string` | The user's dietary restrictions (optional) | Yes | Yes |
| special_needs | `string` | The user's special needs (optional) | Yes | Yes |
| date_of_birth | `string` (formatted `YYYY-MM-DD`, courtesy of MLH) | The user's date of birth (optional) | Yes | Yes |
| school | `string` | The user's school (optional) | Yes | Yes |
| grad_year | `string` | The user's graduation year (optional) | Yes | Yes |
| gender | `string` | The user's gender (optional) | Yes | Yes |
| registration_status | `string` (really an enum) | The user's registration status [with it's own FSM](#Registeration-Status-FSM) | Yes | Sometimes |
| level_of_study | `string` | The user's level of study (optional) | Yes | Yes |
| mlh | `boolean` | Whether the user used mlh | Yes | No |
| day_of | `object` (like a `HashMap<String, Integer>`) | The day-of details of the user | Yes | No |

This is the default object:
```
    doc = { #event is the JSON passed in with all the parameters.
        "email": u_email, # this field must be here.
        "role": { #we enforce that the user is a hacker.
            "hacker": True,
            "volunteer": False,
            "judge": False,
            "sponsor": False,
            "mentor": False,
            "organizer": False,
            "director": False
        },
        "votes": 0,
        "password": password, #this is mandatory and will always be hashed.
        "github": event.get("github", ''),
        "major": event.get("major", ''),
        "short_answer": event.get("short_answer", ''),
        "shirt_size": event.get("shirt_size", ''),
        "first_name": event.get("first_name", ''),
        "last_name": event.get("last_name", ''),
        "dietary_restrictions": event.get("dietary_restrictions", ''),
        "special_needs": event.get("special_needs", ''),
        "date_of_birth": event.get("date_of_birth", ''),
        "school": event.get("school", "Rutgers University"),
        "grad_year": event.get("grad_year", ''),
        "gender": event.get("gender", ''),
        "registration_status": event.get("registration_status", "waitlist" if not is_not_day_of else "unregistered"),
        "level_of_study": event.get("level_of_study", ""),
        "mlh": mlh, #we know this, depending on how the function is called.
        "day_of":{
            "checkIn": False
        }
    }
```

## The Arbitrariness of Queries

When a query is allowed to be arbitrary, it means subtly different things.
An arbitrary read is a [mongo aggregate](https://docs.mongodb.com/manual/reference/operator/aggregation-pipeline/)
and the update allows for any [mongo update](https://docs.mongodb.com/manual/reference/method/db.collection.update/).
