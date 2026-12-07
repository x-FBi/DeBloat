import subprocess

AppDir = "/home/<user>/<app location>"
# This command lists all the packages (apps) on your Android device
# command = "adb shell pm list packages"

# Run the command and capture what it prints on screen
# result = subprocess.run(command, shell=True, capture_output=True, text=True)



# debloat {
#     subprocess.run("["adb shell pm uninstall -k --user 0 com.example.app", shell=True)
# }

# TiVo Un Fuck
# adb shell pm disable-user com.nes.coreservice
def pause():
    programPause = input("Press the <ENTER> key to continue...")



debloat_commands = [
    ["adb shell am kill com.tubitv"],
    ["adb shell am force-stop com.tubitv"],
    ["adb shell am kill tv.pluto.android"],
    ["adb shell am force-stop tv.pluto.android"],
    ["adb shell pm uninstall -k --user 0 com.tubitv"],
    ["adb shell pm uninstall -k --user 0 com.haystack.android"],
    ["adb shell pm uninstall -k --user 0 com.disney.disneyplus"],
    ["adb shell pm uninstall -k --user 0 com.google.android.play.games"],
    ["adb shell pm uninstall -k --user 0 com.google.android.videos"],
    ["adb shell pm uninstall -k --user 0 com.hbo.hbonow"],
    ["adb shell pm uninstall -k --user 0 tv.pluto.android"],
    ["adb shell pm uninstall -k --user 0 com.amazon.amazonvideo.livingroom"],
    ["adb shell pm uninstall -k --user 0 com.google.android.youtube.tvmusic"],
    ["adb shell pm uninstall -k --user 0 com.google.android.youtube.tv"],
    ["adb shell pm uninstall -k --user 0 com.cbs.ott"],
    ["adb shell pm uninstall -k --user 0 com.espn.score_center"],
    ["adb shell pm uninstall -k --user 0 com.apple.atve.androidtv.appletv"],
    ["adb shell pm uninstall -k --user 0 com.hulu.livingroomplus"],
    ["adb shell pm uninstall -k --user 0 ca.bellmedia.cravetv"],
    ["adb shell pm uninstall -k --user 0 com.cbs.ca"],
    ["adb shell pm uninstall -k --user 0 ca.cbc.android.cbctv"],
    ["adb shell pm uninstall -k --user 0 com.discovery.discoveryplus.androidtv"],
    ["adb shell pm uninstall -k --user 0 com.google.android.youtube.tvunplugged"],
    ["adb shell pm uninstall -k --user 0 com.netflix.ninja"],
    ["adb shell pm uninstall -k --user 0 com.quickplay.android.bellmediaplayer"],
    ["adb shell pm uninstall -k —-user 0 com.android.bluetoothmidiservice"],
    ["adb shell pm uninstall -k —-user 0 com.google.android.backdrop"],
    ["adb shell pm uninstall -k —-user 0 com.google.android.feedback"],
    ["adb shell pm uninstall -k —-user 0 com.google.android.marvin.talkback"],
    ["adb shell pm uninstall -k —-user 0 com.google.android.onetimeinitializer"],
    ["adb shell pm uninstall -k —-user 0 com.google.android.sss.authbridge"],
    ["adb shell pm uninstall -k —-user 0 com.google.android.tungsten.setupwraith"],
    ["adb shell pm uninstall -k —-user 0 com.google.android.tv.bugreportsender"],
    ["adb shell pm uninstall -k —-user 0 com.google.android.tv.#ote.service"]
]

debloat_onnbox_commands = [
    ["adb shell pm uninstall -k --user 0 com.utsmta.app"],
    ["adb shell pm uninstall -k --user 0 com.tubitv"],
    ["adb shell pm uninstall -k --user 0 com.discovery.discoveryplus.mobile"]
]   

debloat_tivo_commands = [
    ["adb shell pm uninstall -k --user 0 com.utsmta.app"],
    ["adb shell pm uninstall -k --user 0 com.tivo.tivoplusplayer"],
    ["adb shell pm uninstall -k --user 0 com.tivo.tvlaunchercustomization"],
    ["adb shell pm uninstall -k --user 0 com.droidlogic.overlay"],
    ["adb shell pm uninstall -k --user 0 com.nes.bugtracker"],
    ["adb shell pm uninstall -k —-user 0 com.nes.tvglobalkeyhandler"],
    ["adb shell pm uninstall -k —-user 0 com.nes.daemonservice"],
    ["adb shell pm uninstall -k —-user 0 com.nes.skywayclient"],
    ["adb shell pm uninstall -k —-user 0 com.droidlogic.SubTitleService"],
    ["adb shell pm uninstall -k —-user 0 com.limark.deviqcoreagent"],
    ["adb shell pm uninstall -k --user 0 com.bydeluxe.d3.android.program.starz"],
    ["adb shell pm disable-user com.imdbtv.livingroom"],
    ["adb shell pm disable-user com.tivo.atom"],
    ["adb shell pm disable-user com.sling"]
]
 
installapps = [
    [f"{AppDir}/app1.apk"],
    [f"{AppDir}/app2.apk"],
    [f"{AppDir}/app3.apk"],
    [f"{AppDir}/app4.apk"],
    [f"{AppDir}/etc.apk"]
]       

processes = []

## Global Debloat Function
def debloat_device(debloat_commands):
    for cmd in debloat_commands:
        print(f"Executing: {cmd[0]}")
        try:
            result = subprocess.run(cmd[0], shell=True, capture_output=True, text=True, check=True)
            # Print the output from the device (optional)
            if result.stdout:
                print(f"Output:\n{result.stdout.strip()}")
            else:
                print(f"❌ Failed to execute {cmd[0]}. Error:\n{result.stderr.strip()}")
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to execute {cmd[0]}. Error:\n{e.stderr.strip()}")
            continue  # Continue with the next command even if this one fails


## Debloat OnnBox
def debloat_onnbox(debloat_onnbox_commands):
    for cmd in debloat_onnbox_commands:
        print(f"Executing: {cmd[0]}")
        try:
            result = subprocess.run(cmd[0], shell=True, capture_output=True, text=True, check=True)
            # Print the output from the device
            if result.stdout:
                print(f"Output:\n{result.stdout.strip()}")
            else:
                print(f"❌ Failed to execute {cmd[0]}. Error:\n{result.stderr.strip()}")
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to execute {cmd[0]}. Error:\n{e.stderr.strip()}")
            continue  # Continue with the next command even if this one fails

## Debloat TiVo
def debloat_tivo(debloat_tivo_commands):
    print("Disabling com.nes.coreservice before debloating TiVo apps...")
    try:
        subprocess.run("adb shell pm disable-user com.nes.coreservice", shell=True, check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to disable com.nes.coreservice. Error:\n{e.stderr.strip()}")
        return  # Exit the function if disabling fails
    for cmd in debloat_tivo_commands:
        print(f"Executing: {cmd[0]}")
        try:
            result = subprocess.run(cmd[0], shell=True, capture_output=True, text=True, check=True)
            # Print the output from the device (optional)
            if result.stdout:
                print(f"Output:\n{result.stdout.strip()}")
            else:
                print(f"❌ Failed to execute {cmd[0]}. Error:\n{result.stderr.strip()}")
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to execute {cmd[0]}. Error:\n{e.stderr.strip()}")
            continue  # Continue with the next command even if this one fails

## Install Apps
def app_install(installapps):
    # First Install new AMPProTV App
    # I have commented this out, uncomment if you're using AMPPRO and change your <code> to your code
    #try:
    #    result = subprocess.run("curl -L 'https://panel.amppro.tv/api/v1/update/latest?uid=<code>' -o /tmp/temp.apk && adb install /tmp/temp.apk && rm /tmp/temp.apk", shell=True, capture_output=True, text=True)
    #except subprocess.CalledProcessError as e:
    #    print(f"❌ Failed to install AMPProTV App. Error:\n{e.stderr.strip()}")

    for cmd in installapps:
        print(f"Installing: {cmd[0]}")
        try:
            # subprocess.run blocks execution until the command finishes
            result = subprocess.run(["adb", "install", cmd[0]], capture_output=True, text=True, check=True)
            
            # Print the output from the device
            if result.stdout:
                print(f"Output:\n{result.stdout.strip()}")
            else:
                print(f"❌ Failed to install {cmd[0]}. Error:\n{result.stderr.strip()}")
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install {cmd[0]}. Error:\n{e.stderr.strip()}")
            continue  # Continue with the next APK even if this one fails

### START APP
if __name__ == "__main__":
# Debloat Device
    while True: 
        input_debloat = input("Do you want to debloat your device? (y/n): ")
        if input_debloat.lower() in ["yes", "y"]:
            debloat_device(debloat_commands)
            input_device_type = input("Press \n 1) for Onn \n 2) for Tivo \n 3) for Google Streamer \n 4) for Default Android) \n 5) Firestick > FireOS 5 \n 6) for Firestick < FireOS 7 ")
            if input_device_type == "1":
                debloat_onnbox(debloat_onnbox_commands)
                break
            elif input_device_type == "2":
                debloat_tivo(debloat_tivo_commands)
                break
            elif input_device_type == "3":
                print("No yet implemented Debloating for Google Streamer...")    
                break
            elif input_device_type == "4":
                print("No yet implemented Debloating for Default Android...")
                break
            elif input_device_type == "5":
                print("No yet implemented Debloating for Firestick > FireOS 5...")
                break
            elif input_device_type == "6":
                print("No yet implemented Debloating for Firestick < FireOS 7...")
                break

        elif input_debloat.lower() in ["no", "n"]:
            print("Debloating Skipped.")
            break
        else:
            print("Invalid input. Please enter 'y' or 'n'.")
# Install Apps
    while True: 
        input_install = input("Do you want to install apps on your device? (y/n): ")
        if input_install.lower() in ["yes", "y"]:
            app_install(installapps)
            break
        elif input_install.lower() in ["no", "n"]:
            print("App installation skipped.")
            break
        else:
            print("Invalid input. Please enter 'y' or 'n'.")   
# Google Updates
    while True: 
        input_reboot = input("Did you want to run Google PlayStore Updates? (Y/n): ")
        if input_reboot.lower() in ["yes", "y"]:
            subprocess.run("adb shell am start -a com.google.android.finsky.VIEW_MY_DOWNLOADS -p com.android.vending", shell=True)
            print("Running Google PlayStore Updates...")
            pause()
            break
        elif input_reboot.lower() in ["no", "n"]:
            print("PlayStore updates skipped.")
            break
        else:
            print("Invalid input. Please enter 'y' or 'n'.")
# Remove Google Account
    while True: 
        input_remove_account = input("Did you want to remove your Google Account? (Y/n): ")
        if input_remove_account.lower() in ["yes", "y"]:
            subprocess.run("adb shell am start -a android.settings.SETTINGS", shell=True)
            print("Removing Google Account...")
            pause()
            break
        elif input_remove_account.lower() in ["no", "n"]:
            print("Google Account removal skipped.")
            break
        else:
            print("Invalid input. Please enter 'y' or 'n'.")    
# Projectivy Start -- I'll comment my specific settings out.
    while True: 
        input_projectivy = input("Did you want to start Projectivy? (Y/n): ")
        if input_projectivy.lower() in ["yes", "y"]:
            subprocess.run("adb shell monkey -p com.spocky.projengmenu 1", shell=True)
            #subprocess.run("adb shell mkdir /sdcard/Download/ProjectBackUp/", shell=True) # Make a director on the device to upload my settings to
            #subprocess.run(f"adb push {AppDir}/projectivy-settings.plbackup /sdcard/Download/ProjectBackUp/", shell=True) # Upload my previously saved settings to the device
            #subprocess.run(f"adb push {AppDir}/yt.png /sdcard/Download/", shell=True) # I replace smart tube icon and name with the YouTube Icon -- not included.
            subprocess.run("adb shell pm disable-user --user 0 com.google.android.apps.tv.launcherx ", shell=True)
            subprocess.run("adb shell pm disable-user --user 0 com.google.android.tungsten.setupwraith", shell=True)
            print("Starting Projectivy and copying files...")
            print("Settings Were Changed, Please recheck your Wifi Connection.")
            pause()
            break
        elif input_projectivy.lower() in ["no", "n"]:
            print("Projectivy start skipped.")
            break
        else:
            print("Invalid input. Please enter 'y' or 'n'.")    
    # The End
    print("All tasks completed. Exiting the program.")    
