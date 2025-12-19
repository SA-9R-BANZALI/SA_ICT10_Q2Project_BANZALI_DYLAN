from pyscript import document

club_info = {
    "basketball": {
        "name": "Basketball Club",
        "description": "Ball is life means to enjoy playing, but also the training.",
        "meeting_time": "3:00 PM - 6:00 PM",
        "location": "Gymnasium",
        "advisor": "Euri Banzali",
        "members": 9,
        "category": "Sports"
    },
    "language": {
        "name": "Language Club",
        "description": "To talk is to communicate, learn how to speak right.",
        "meeting_time": "3:00 PM - 6:00 PM",
        "location": "Library",
        "advisor": "Eulan Banzali",
        "members": 10,
        "category": "Academic"
    },
    "arts": {
        "name": "Arts Club",
        "description": "Master creativity with drawing, painting, and artistic expression.",
        "meeting_time": "3:00 PM - 6:00 PM",
        "location": "Arts Room",
        "advisor": "Dylan Banzali",
        "members": 11,
        "category": "Arts"
    }
}

def show_club_info(event=None):
    selected_club = document.getElementById("club-select").value
    info = club_info.get(selected_club, None)

    if not info:
        document.getElementById("club-info").innerHTML = "Please select a club."
        return

    output = f"""
CLUB NAME: {info['name']}
DESCRIPTION: {info['description']}
MEETING TIME: {info['meeting_time']}
LOCATION: {info['location']}
MODERATOR: {info['advisor']}
NUMBER OF MEMBERS: {info['members']}
CATEGORY: {info['category']}
    """
    document.getElementById("club-info").innerHTML = output