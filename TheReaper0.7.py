import subprocess
import time
import random
from pywinauto import Desktop
from datetime import datetime


edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
profiles = open("Profiles.txt", "r")
PFpath="--profile-directory="
Error=0

def OpenTheBrowser(Profile):
    subprocess.Popen(
        [
            edge_path,
            "--start-maximized", 
            Profile
        ]
    )


def FindTheBrowser():

    start_time = time.time()
    desktop = Desktop(backend="uia")
    
    while time.time() - start_time < 15:

        for window in desktop.windows():
            title = window.window_text()
            
            if ("Microsoft Edge" in title or "Edge" in title) and (
                title or "New Tab" in title or "new tab" in title.lower()
            ):
                print(f"Found window: {title}")
                return window
    print("ne namiram prozoreca")
    return


def FindTheExtention(edge_window): 

    print("\nTursq extentiona")
      
    all_buttons = edge_window.descendants(control_type="Button")
    
    for button in all_buttons:
        try:
            auto_id = button.get_properties().get('automation_id', '')
            if auto_id == "view_1018":
                print("Namerih go!!!!")
                return button
        except:
            continue
    
    print("Pich nqma go")
    return 
 
  
def FindPopup(window, timeout=5):

    print("\n Widq li edin prozorec deto se poqwi. Da? Ami az ne, sq go tursq")
    start_time = time.time()
    
    while time.time() - start_time < timeout:
        panes = window.descendants(control_type="Pane")
        for pane in panes:
            try:
                class_name = pane.class_name()
                if "ExtensionPopup" in class_name:
                    print("Namerih go wsichko e OK")
                    return pane
            except:
                continue
    print("Ne namerih popupa WSICHKO E UZHASNO")
    return


def InteractWithThePopup(popup):
    print("\nTursq butona na extentiona")
    buttons = popup.descendants(control_type="Button")
    for i, btn in enumerate(buttons):
        try:
            autoID = btn.get_properties().get('automation_id', '')
            if "desktopButton" in autoID:
                print(f"Namerih go wsichko e topa")
                return btn
        except:
            continue
    print("\nButona go nqma PISNA MI PISNA MI")
    return




def SearchURL(edge_window, url):

    print("\nTursq tursachakta")
    edits = edge_window.descendants(control_type="Edit")
    for edit in edits:
        try:
            autoID = edit.get_properties().get('automation_id', '')
            if autoID == "view_1022":
                print(f"Namerih q")
                time.sleep(0.7)
                edit.click_input()
                time.sleep(0.7)
                edit.type_keys("^a")
                edit.type_keys(url)
                time.sleep(0.7)
                edit.type_keys("{ENTER}")
                time.sleep(5)
                return True
        except:
            continue
    print(f"\nNQMA Q BRATLE")
    return False


def GetURL(edge_window):

    edits = edge_window.descendants(control_type="Edit")
    for i, edit in enumerate(edits):
        try:
            
            url = edit.get_value()
            if url and len(url) > 5:  
                return url
        except:
            pass
                
        try:
            url = edit.element_info.get_value()
            if url and len(url) > 5:
                print(f"Nameren URL v Edit {i} (element_info): {url}")
                return url
        except:
            pass
        
    
    print("NE USPQH DA GO NAMERQ")
    return None


def FindActivities(edge_window):

    print("\nTursq dneshnite 3 linka za aktivnosti...")

    all_links = edge_window.descendants(control_type="Hyperlink")
    ActivityCards = []
    
    for link in all_links:
        try:
            ClassName = link.class_name()
            if 'ds-card-sec' in ClassName:
                rect = link.rectangle()
                ActivityCards.append({
                    'element': link,
                    'y_position': rect.top,
                    'x_position': rect.left,
                    'rect': rect
                })
        except Exception as e:
            continue
    
    if not ActivityCards:
        print("Ne wizhdam daily butonite")
        return 
    
    from collections import defaultdict
    rows = defaultdict(list)
    for card in ActivityCards:
        rows[card['y_position']].append(card)
    

    sorted_rows = sorted(rows.items())
    if sorted_rows:
        first_row_y, first_row_cards = sorted_rows[0]
        print(f"\nWzimam trite karti za denq ot red: Y={first_row_y}")
        
        first_row_cards.sort(key=lambda card: card['x_position'])
        
        return [card['element'] for card in first_row_cards[:3]]


def ClickActivities(edge_window):
    
    ACards = FindActivities(edge_window)
    if not ACards: return False
    ClickCards = ACards[:3]

    for i, card in enumerate(ClickCards, 1):
        try:
            card.click_input()
            time.sleep(3.5)
            edge_window.type_keys("^w")  
            time.sleep(2)   
            edge_window.set_focus()
            time.sleep(3)

        except Exception as e:
            print(f"Tozi buton e oburkan {i}: {e}")
            return False
    
    print("\nVsichki 3 karti sa kliknati")
    return True

def FindPointsAmount(edge_window):

    texts = edge_window.descendants(control_type="Text")
    
    PointsNext = False
    
    for elem in texts:
        try:
            
            content = elem.texts()
            if not content:
                continue
            if isinstance(content, list):
                text = ' '.join(content).strip()
            else:
                text = str(content).strip()

            if PointsNext:
                if text:
                    return text
                else:
                    PointsNext = False 
                
            if "Available points" in text:
                PointsNext = True
                continue
        except Exception as e:
            continue
    return
    

def WFTRTTUTTE(edge_window, timeout=500):

    completion_urls = [
        "play.google.com/store/apps/details?id=com.strifelab.raweceek",
        "andreacorriga.com/rewards-search-automator/thanks"
    ]
    
    start_time = time.time()
    
    while time.time() - start_time < timeout:
        try:
            current_url = GetURL(edge_window)            
            if current_url:
                for url in completion_urls:
                    if url in current_url:
                        print(f"Extentiona Swurshi")
                        return True
        except Exception as e:
            print("Ne namiram link shte chakame do timeout")
            pass
        
        time.sleep(5) 
    
    print(f"\nBratle lowkey timeountahme taka che ima bug ama nishto")
    return True

def MemoriesOfHopesAndDreams(points):    
    filename = "ProfilePointsCurrent.txt"
    history = "ProfilePointsHistory.txt"
    time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as f:

            f.write(f"Points as of - {time}\n")
            f.write(f"{'Profile':<20} {'Points':>10} {'Errors':>10}\n")
            f.write("-" * 60 + "\n")
            for data in points: 
                profile = data.get('profile', 'Unknown')
                point = data.get('points', 'N/A')
                error = data.get('Errors', 'N/A')
                if error==0:
                    error="No"
                else: error="Yes"
                print(f"profile: {profile}; points: {point}; Errors: {error};")
                f.write(f"{profile:<20} {point:>10} {error:>10}\n")

    except Exception as e:
        print(f"Dori spomenite im bqha otneti... Mozhebi naistina e beznadezhdno1 {e}")
    
    try:
        with open(history, 'a', newline='', encoding='utf-8') as f:

            f.write(f"\n--- {time} ---\n")
            f.write("-" * 60 + "\n")
            for data in points: 
                profile = data.get('profile', 'Unknown')
                point = data.get('points', 'N/A')
                error = data.get('Errors', 'N/A')
                if error==0:
                    error="No"
                else: error="Yes"
                f.write(f"{profile:<20} {point:>10} {error:>10}\n")
        return True
    except Exception as e:
        print(f"Dori spomenite im bqha otneti... Mozhebi WSICHKO e beznadezhdno {e}")
        return False
    
    
AllPoints = []
for Baev in profiles:
    Error = False
    TrueBaev=PFpath+Baev
    print(f"\n")
    print(f"\n{'='*50}")
    print(f"Connected to profile: {Baev}")
    print('='*50)
    
    OpenTheBrowser(TrueBaev)
    time.sleep(3)    
    window = FindTheBrowser()
    if window: window.set_focus()
    else: 
        print("Propuskame profila")
        Error = True
        continue

    window.type_keys("{F11}")
    time.sleep(0.5)
    Nameren=SearchURL(window, "https://rewards.bing.com/")

    points = FindPointsAmount(window)

    window.type_keys("{PGDN}")

    aktivnosti=True
    if(Nameren==False):
        print("Propuskam butonite i puskam extentiona")
        Error = True
        aktivnosti=False

    if aktivnosti==True:
        Karti=ClickActivities(window)
        if(Karti==False):
            Error = True
            print("Propuskam butonite i puskam extentiona")
        
    time.sleep(1)
    window.type_keys("{F11}")
    time.sleep(2)
    button=FindTheExtention(window)
    if not button:
        print("Propuskame profila")
        Error = True
        continue

    button.click_input()
    time.sleep(0.9)

    popup = FindPopup(window)
    if not popup:
        print("Propuskame profila")
        Error = True
        continue
    
    
    ActivationBTN=InteractWithThePopup(popup)
    if not ActivationBTN:
        print("Propuskame profila")
        Error = True
        continue
    ActivationBTN.click_input()
    
    TheEnd=WFTRTTUTTE(window)

    if TheEnd==True: window.close() 
    if points:
        AllPoints.append({
            'profile': Baev.strip(),
            'points': points,
            'Errors': Error
        })
    else:
        AllPoints.append({
            'profile': Baev.strip(),
            'points': "No info",
            'Errors': Error
        })

    print(f"\n{'='*50}")
    print(f"Profil: {Baev} potuna w krajniq si sun, zutwata bawno se dwizhi kum sledwashtiq")
    print('='*50)
    time.sleep(4)

print("\nMozhebi wsichki tezi profili prikluchiha zhiwota si... Mozhebi za tqh sustoqnotot e ednakwo wse edno na sa bili rodeni... No ne e taka. Te sushtestwuwaha, te zhiwqha. I sega ostanaloto ni dokazatelstwo za towa shte go zapishem s nadezhdata che nasheto sushto shte bude.")
MemoriesOfHopesAndDreams(AllPoints)

print(f"\n{'='*50}")
print(f"Minah prez wsichki profili")
print('='*50)
time.sleep(30)