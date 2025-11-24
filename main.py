#
from pyscript import display, document

def Glee1(e):



    Glee = {
    'description': 'A club where you can sing to your hearts content',
    'Meeting Time' : 'Mon and Thurs 3-4:30 PM',
    'location' : 'music room', 
    'Moderator' : 'Miss Loyola',
    'Number of Members' : '67',
    'Category' : 'Non Academic',
    }
    document.getElementById("output").innerHTML = ""
    

    

    display(f'{Glee['description']}', target='output')
    display(f'{Glee['Meeting Time']}', target='output')
    display(f'{Glee['location']}', target='output')
    display(f'{Glee['Moderator']}', target='output')
    display(f'{Glee['Number of Members']}',target='output')
    display(f'{Glee['Category']}', target='output')

    
def ComArts3(e):
    ComArts = {
    'description': 'A club where you can learn how to public speak better',
    'Meeting Time' : 'Mon and Tues 2:30-3:30 PM',
    'location' : 'Room 710', 
    'Moderator' : 'Sir Loreto',
    'Number of Members' : '67',
    'Category' : ' Academic',
    }
    document.getElementById("output").innerHTML = ""

    display(f'{ComArts['description']}', target='output')
    display(f'{ComArts['Meeting Time']}', target='output')
    display(f'{ComArts['location']}', target='output')
    display(f'{ComArts['Moderator']}', target='output')
    display(f'{ComArts['Number of Members']}',target='output')
    display(f'{ComArts['Category']}', target='output')
def SocSci2(e):
    SocSci = {
    'description': 'A club where you learn your culture, and learn how to do a mock MUN',
    'Meeting Time' : 'tues 2-4 PM',
    'location' : 'Room 705', 
    'Moderator' : 'Miss Neena',
    'Number of Members' : '67',
    'Category' : 'Academic',
    }
    document.getElementById("output").innerHTML = ""

    display(f'{SocSci['description']}', target='output')
    display(f'{SocSci['Meeting Time']}', target='output')
    display(f'{SocSci['location']}', target='output')
    display(f'{SocSci['Moderator']}', target='output')
    display(f'{SocSci['Number of Members']}',target='output')
    display(f'{SocSci['Category']}', target='output')