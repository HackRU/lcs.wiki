# Getting started with LCS
being a serverless aplication lcs is a little different than your average
flask application.

## the gist of serverless
functions (and their dependancies) live in aws lambda. we use a service
called api gateway to route http requests to those functions and call them.
this seems a little complicated but we get the benifit of functions scaling
independantly, and are only charged per function execution instead of for
every hour we have a server running. the serverless framework is a tool
that allows us to write a somewhat simple yaml file and configure all of
these things that live in aws, so that we do have to click a whole bunch of
stuff in the ui to setup services by hand and configure them in the ui.
there is a lot of junk in here so, its not recommended to attempt setting
stuff up by hand, and it was painful to manage it without the serverless
framework.

## prerequisites
this guide assumes you have a linux like enviroment or can produce one.
you will need to have the following installed.
- python3
- pip
- virtualenv
- npm
- serverless (`npm install -g serverless`)
- mongodb

## setup a local python enviroment
this sets up a local python enviroment.
- `virtualenv -p python3 env`
- `source env/bin/activate`
- `pip install -r requirements.txt`
- `cp config.example.py config.py`
- edit your config.py and change `DB_URI` to point to your local mongodb
you will need to run `source env/bin/activate` whenever you want to work
on lcs code. you can escape by typing `deactivate`

## running tests
`python -m pytest tests/`

## linting
this will check your code for issues and you should ideally do this before
pushing or else travis will complain
`pylint *.py`

## who is travis
travis is a magical man who lives in the cloud and runs tests/lints the code
whenever you push code to a branch or open a pr. if he smiles apon your code
you may proceed to everlasting glory

## setting up to use serverless
again you need `npm` and `serverless` already installed
- `npm install`

## using serverless local dev server
**CURENTLY NOT WORKING**
i know this sounds like an oxy moron but this is probably closer to the dev
experience you are used to. you can run lcs on localhost and send requests
to it.
- `sls offline start`
- a local server will be started on localhost:3000

## generating token.pickle
- `python3`
- now that your in the python shell `import cal_announce`
- `cal_announce.gen_token()`
- visit the link it gives you
- login to the rnd email
- copy the code on the screen and paste it in the terminal
- it will now give you your token.pickle

## setting up aws access for deploys
- secure access to aws credentials by either
  - signing up for aws free teir and getting your own key
  - or begging someone in rnd to give you an access key/iam account
- setup aws credentials by either
  - setting `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`
  - or setting up `~/.aws/credentials`
- if you can use the `aws` command line tool then you should be good

## deploying to dev
- make sure the current `config.py` has all the dev config options
- make sure you have a token.pickle file
- `sls deploy`

## deploying to prod
- make sure the current `config.py` has all the dev config options
- make sure you have a token.pickle file
- `sls deploy --stage prod`
