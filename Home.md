# LCS

A registration backend primarily for hackathons. This sits on the web as an API that lets you integrate a website and mobile applications.
We also support QR-code based registration so that hackers (or attendees) can sign-in using QR codes.

## Why LCS?

It's called the **L**udicrous **C**ard **S**ystem since, ludicrously, it's run two hackathons, and the goal is for frontends (apps, sites, bots, commandline interfaces, a plugin into Tony Stark's JARVIS, etc.) to have a "card" system where information is formatted into cards and the most relevant ones pop-up as needed.

## How to deploy?

There are really two major steps: having a DB and hosting the API.

### Step 0: the DB

We currently don't have SQL compatibility. This is intentional: hackathons aren't run with enough foresight to justify a rigid schema. Hence, we intend this to be run with Mongo. Hence, the first step is to have a mongo instance up and running. We used [mLab](https://mlab.com/) for convenience, but host as you wish.

Just remember to host the DB in a way that is always accessible.

### Step 1: Host the API

Make a copy of [config.py.example](https://github.com/HackRU/LCS/blob/master/config.py.example) and edit the parameters as needed.
Then all you have to do is make AWS lambdas and point an API at it.