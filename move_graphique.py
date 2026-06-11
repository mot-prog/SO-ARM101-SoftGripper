import tkinter as tk

from lerobot.motors.feetech import FeetechMotorsBus

from robot_config import MOTEURS_FOLLOWER, PORT_USB

# limites raporchées au cas ou
LIMITES = {
    "shoulder_pan": (1370, 2051, 3400),
    "shoulder_lift": (150, 2044, 4095),
    "elbow_flex": (150, 2047, 4095),
    "wrist_flex": (50, 2046, 4000),
    "gripper": (2022, 2046, 3400),
}

bus = FeetechMotorsBus(port=PORT_USB, motors=MOTEURS_FOLLOWER)
bus.connect()

root = tk.Tk()
root.title("GUI SO-ARM100")
root.geometry("550x450")

sliders = {}
directions = {}
oscillation_active = False


def update_motor(nom_moteur, valeur):
    bus.write("Goal_Position", nom_moteur, int(float(valeur)), normalize=False)


def toggle_oscillation():
    global oscillation_active
    oscillation_active = not oscillation_active
    if oscillation_active:
        btn_osciller.config(text="Stop Oscillation")
        osciller()
    else:
        btn_osciller.config(text="Démarrer Oscillation")


def osciller():
    if not oscillation_active:
        return
    for nom, slider in sliders.items():
        val_actuelle = slider.get()
        mini, _, maxi = LIMITES[nom]
        pas = (maxi - mini) // 40
        if directions[nom] == 1 and val_actuelle + pas >= maxi:
            directions[nom] = -1
        elif directions[nom] == -1 and val_actuelle - pas <= mini:
            directions[nom] = 1
        nouvelle_valeur = val_actuelle + (pas * directions[nom])
        slider.set(nouvelle_valeur)
        update_motor(nom, nouvelle_valeur)
    root.after(40, osciller)


for nom, (mini, pos, maxi) in LIMITES.items():
    frame = tk.Frame(root)
    frame.pack(padx=20, pady=10, fill="x")
    label = tk.Label(frame, text=nom, width=15, anchor="w")
    label.pack(side="left")
    slider = tk.Scale(frame, from_=mini, to=maxi, orient="horizontal", length=300)
    slider.set(pos)
    slider.pack(side="left", padx=10)
    slider.bind(
        "<ButtonRelease-1>", lambda event, n=nom, s=slider: update_motor(n, s.get())
    )
    sliders[nom] = slider
    directions[nom] = 1

btn_osciller = tk.Button(root, text="Démarrer Oscillation", command=toggle_oscillation)
btn_osciller.pack(pady=20)


def on_closing():
    global oscillation_active
    oscillation_active = False
    bus.disconnect(disable_torque=False)
    root.destroy()


root.protocol("WM_DELETE_WINDOW", on_closing)
root.mainloop()
