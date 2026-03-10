# Multiprofile-search-automator
========Description========
This is an extention that can automatically collect the daily points for multiple microsoft edge accounts, while also giving data about the state of each account.
It uses a modified version of a reward search automator made by Andrea Corriga or also known as asostrife on github. (I will upload the modified version at some point but the original has some bugs that stop it from working smoothly)

========How to use========
First you connect each account you want to use to one profile on your edge browser.
Then you put the extention i mentioned earlier on each profile and pin it to the taskbar (it needs to be the only one pinned there to work)
Then you can run this command:
reg query HKEY_CURRENT_USER\Software\Microsoft\Edge\Profiles /s /v ShortcutName > %userprofile%\Desktop\EdgeProfiles.txt
which will create a .txt file on your desktop with the actual names of each profile.
Then on each row you put one of those profiles in the profiles.txt file.
And then it should be ready to use

========Notes========
There can sometimes be a glitch because the automator uses the adress bar to go to the reward page where another link takes priority and goes there instead. If that happens you can ifx it by removing the false link as a reccomendation in the adress bar.
THIS IS A WORK IN PROGRESS: There are still a lot of things to make and improve