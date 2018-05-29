state_graph = {
    "unregistered": { #unregistered = did not fill out all of application.
        "registered": True #they can fill out the application.
    },
    "registered": { #they have filled out the application.
        #all transitions out of this are through the voting
        #system are require admins to have voted.
        "rejected": False,
        "confirmation": False,
        "waitlist": False
    },
    "rejected": { #the user is "rejected". REMEMBER: they see "pending"
        #only an admin may check a user in.
        "checked-in": False
    },
    "confirmation": { #This is when a user may or may not RSVP.
        #they get to choose if they're coming or not.
        "coming": True,
        "not-coming": True
    },
    "coming": { #they said they're coming.
        #they may change their mind, but only we can finalize
        #things.
        "not-coming": True,
        "confirmed": False,
        "checked-in": False #TODO: remove when there are many waves
    },
    "not-coming": { #the user said they ain't comin'.
        #They can always make a better decision.
        #But only we can finalize their poor choice.
        "coming": True,
        "waitlist": False
    },
    "waitlist": { #They were waitlisted. (Didn't RSVP, or not-coming.)
        #Only we can check them in.
        "checked-in": False
    },
    "confirmed": { #They confirmed attendance and are guarenteed a spot!
        #But only we can check them in.
        "checked-in": False
    }
}

print(';'.join(j.replace('-', '_') + '->' + i.replace('-','_') + ('' if state_graph[j][i] else '[style=dashed;label="Admin only"]') for j in state_graph for i in state_graph[j]))
