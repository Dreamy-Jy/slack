"""Add the user labels to the silkscreen of slack.kicad_pcb.

What it does (text edits only, no part moves):
1. Adds 53 silkscreen items: cut-out tags POWER, RESET, SWD, USB-C, BATTERY, CHRG, PLUG;
   the words ON, OFF, D, G, C; corner marks round SW83, SW84, J3, J1, J2;
   one rounded box round the two lights (D90, D87, R52, R53).
2. Puts each item into the group of its part, so labels move with the parts.
3. Hides the printed names of SW83, J3, J1, R52, R53, D87, D90, FL1, C53 (the labels cover them).

Save the board and close KiCad first. Commit first: git is the undo.
Run from the repo: python3 hardware/scripts/electronics_migrations/20261229T1130-pcb-user_labels.py
"""
import pathlib

BOARD = pathlib.Path(__file__).resolve().parents[2] / "v1-electronics" / "slack.kicad_pcb"
HIDE = ["SW83", "J3", "J1", "R52", "R53", "D87", "D90", "FL1", "C53"]
GROUPS = {
    "5e767115": [
        "435342e7-e012-4525-9313-61546c16d9df",
        "50d83a88-7536-4cce-b315-94d52177c1ec",
        "68e072ae-d541-4831-9fab-1576287cf7df",
        "8cc98857-849e-4045-925f-eb88426441ae",
        "9f9f34f4-2b46-4ec5-b3e1-74fe07d90f02"
    ],
    "75645eb7": [
        "021413c5-27d0-45dc-805f-24017154a3f3",
        "093c582d-9460-4856-8988-7b466dd32f6f",
        "2a6088de-6271-4bdd-919c-8fbe23382dc2",
        "6953d852-851d-4b63-91ad-ea1e5e2086a1",
        "778245a8-21f3-4cde-b261-8f9516364db7",
        "7a419a36-b60d-4d68-924e-ad0653789d7b",
        "8310c678-52bd-4d3e-974f-2e18d7703b16",
        "8875c268-9985-4051-832c-f85367280db9",
        "90b0f135-6af2-4ce9-a973-32bb93b71778",
        "b7582ba4-45ef-4780-8f28-dab811685966",
        "d803be80-35ba-433d-bb6f-40809ae9052a"
    ],
    "ee6ec657": [
        "0a7056fc-0c0f-451d-8502-0d2fb4f7d02b",
        "0eab158f-1ece-4159-80a6-57c7e19d55c6",
        "3ecf25f9-c365-4fa5-beb2-b95c781d4f60",
        "4089934a-fe21-4f3f-b963-3036072b9f54",
        "432e890e-22a7-4242-b560-35ba157c53bf",
        "4fee9b6a-50b9-4342-827e-5972fbbbd6ee",
        "55a1f04a-440e-4a84-a3d8-61d8b7ef6aca",
        "81d775db-92ae-4f2f-90b3-bbec3e2029d5",
        "f502754a-168c-4a6f-a34c-ed8186fc4126"
    ],
    "c3d723d9": [
        "040bc92f-2b43-4dac-910c-3d8241a0ef0b",
        "10ffdd33-8dce-487b-9896-647f53c5ba06",
        "1115c57c-98c5-480b-bbf7-a0c32fa075a4",
        "13047622-f527-46c1-b114-e4ea37bf1ea4",
        "31134c88-64d0-4302-a552-02742e544253",
        "39590ced-ceeb-46d0-8f2b-788f72f0e20f",
        "3e723a88-da62-4156-82ac-fadd5689060e",
        "4588d270-e99a-487b-bc70-136ae291ff59",
        "4b6d5934-bfd6-497b-88e3-682887f37005",
        "5399a878-816d-44a0-b2d4-13569dd1db1d",
        "56be9629-fd2d-45e5-8be7-2566777487a7",
        "59552feb-cf25-4a93-9e7e-59659717d6ab",
        "621d8c36-9465-40a7-8356-c93b3b1429ac",
        "6900b2ae-31df-42c1-8e1c-5e4f7accf54e",
        "6d295c25-10dc-4ceb-8ebe-b98ebc314e4b",
        "876af228-a73e-41fa-bebc-70645476f158",
        "9144493b-5924-437d-929a-8a15734e5df6",
        "a1e12255-8712-407d-ac51-0202f5f1bd41",
        "a5f09b68-a9f7-4999-a608-88e49955eeff",
        "af185015-472d-4664-84e0-62b0f7b31b82",
        "b9cb7d5f-a8ba-49a3-814e-ef5bf1a22833",
        "c08274d4-2c26-4aa8-816c-8a767f5cfa00",
        "c2b9b2c5-186d-496e-9cb1-fdc98368ba93",
        "c3e5a527-41f3-4865-9c82-ca6533ade6ae",
        "c5100a68-1c33-4912-a7fd-5d999c568013",
        "e41261a7-cd5e-495b-9e92-dfc8772f7383",
        "f877c262-4c0b-4993-93ec-16a2fd9ee240",
        "feb37c6c-8b90-4791-8a27-f4643ee850c7"
    ]
}
ITEMS = r"""	(gr_line
		(start 171.4 33)
		(end 171.4 31.7)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "876af228-a73e-41fa-bebc-70645476f158")
	)
	(gr_line
		(start 171.4 33)
		(end 172.7 33)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "39590ced-ceeb-46d0-8f2b-788f72f0e20f")
	)
	(gr_line
		(start 180.1 33)
		(end 178.799999 33)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "af185015-472d-4664-84e0-62b0f7b31b82")
	)
	(gr_line
		(start 180.1 33)
		(end 180.1 31.7)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "a1e12255-8712-407d-ac51-0202f5f1bd41")
	)
	(gr_line
		(start 196.75 19.45)
		(end 196.75 20.75)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "621d8c36-9465-40a7-8356-c93b3b1429ac")
	)
	(gr_line
		(start 196.75 19.45)
		(end 198.05 19.45)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "c3e5a527-41f3-4865-9c82-ca6533ade6ae")
	)
	(gr_line
		(start 196.75 28.65)
		(end 196.75 27.349999)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "c5100a68-1c33-4912-a7fd-5d999c568013")
	)
	(gr_line
		(start 196.75 28.65)
		(end 198.05 28.65)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "31134c88-64d0-4302-a552-02742e544253")
	)
	(gr_line
		(start 197.8 30.6)
		(end 197.8 31.9)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "f877c262-4c0b-4993-93ec-16a2fd9ee240")
	)
	(gr_line
		(start 197.8 30.6)
		(end 199.1 30.6)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "e41261a7-cd5e-495b-9e92-dfc8772f7383")
	)
	(gr_line
		(start 197.8 36.2)
		(end 197.8 34.9)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "4b6d5934-bfd6-497b-88e3-682887f37005")
	)
	(gr_line
		(start 197.8 36.2)
		(end 199.1 36.2)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "9144493b-5924-437d-929a-8a15734e5df6")
	)
	(gr_line
		(start 202.9 19.45)
		(end 201.6 19.45)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "b9cb7d5f-a8ba-49a3-814e-ef5bf1a22833")
	)
	(gr_line
		(start 202.9 19.45)
		(end 202.9 20.75)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "a5f09b68-a9f7-4999-a608-88e49955eeff")
	)
	(gr_line
		(start 202.9 28.65)
		(end 201.6 28.65)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "56be9629-fd2d-45e5-8be7-2566777487a7")
	)
	(gr_line
		(start 202.9 28.65)
		(end 202.9 27.349999)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "5399a878-816d-44a0-b2d4-13569dd1db1d")
	)
	(gr_line
		(start 203.1 50)
		(end 203.1 51.3)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "0eab158f-1ece-4159-80a6-57c7e19d55c6")
	)
	(gr_line
		(start 203.1 50)
		(end 204.4 50)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "3ecf25f9-c365-4fa5-beb2-b95c781d4f60")
	)
	(gr_line
		(start 203.1 55.9)
		(end 203.1 54.6)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "81d775db-92ae-4f2f-90b3-bbec3e2029d5")
	)
	(gr_line
		(start 203.1 55.9)
		(end 204.4 55.9)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "f502754a-168c-4a6f-a34c-ed8186fc4126")
	)
	(gr_line
		(start 204.6 24.6)
		(end 204.6 23.3)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "68e072ae-d541-4831-9fab-1576287cf7df")
	)
	(gr_line
		(start 204.6 24.6)
		(end 205.9 24.6)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "435342e7-e012-4525-9313-61546c16d9df")
	)
	(gr_line
		(start 205.2 30.6)
		(end 203.899999 30.6)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "c2b9b2c5-186d-496e-9cb1-fdc98368ba93")
	)
	(gr_line
		(start 205.2 30.6)
		(end 205.2 31.9)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "6900b2ae-31df-42c1-8e1c-5e4f7accf54e")
	)
	(gr_line
		(start 205.2 36.2)
		(end 203.899999 36.2)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "59552feb-cf25-4a93-9e7e-59659717d6ab")
	)
	(gr_line
		(start 205.2 36.2)
		(end 205.2 34.9)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "040bc92f-2b43-4dac-910c-3d8241a0ef0b")
	)
	(gr_line
		(start 215.5 24.6)
		(end 214.2 24.6)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "50d83a88-7536-4cce-b315-94d52177c1ec")
	)
	(gr_line
		(start 215.5 24.6)
		(end 215.5 23.3)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "9f9f34f4-2b46-4ec5-b3e1-74fe07d90f02")
	)
	(gr_line
		(start 216 17.7)
		(end 216 24.7)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "90b0f135-6af2-4ce9-a973-32bb93b71778")
	)
	(gr_arc
		(start 216 17.7)
		(mid 216.146446 17.346446)
		(end 216.5 17.2)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "093c582d-9460-4856-8988-7b466dd32f6f")
	)
	(gr_line
		(start 216 21.2)
		(end 222.085872 21.2)
		(stroke
			(width 0.15)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "8310c678-52bd-4d3e-974f-2e18d7703b16")
	)
	(gr_line
		(start 216.5 17.2)
		(end 221.585872 17.2)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "6953d852-851d-4b63-91ad-ea1e5e2086a1")
	)
	(gr_arc
		(start 216.5 25.2)
		(mid 216.146446 25.053553)
		(end 216 24.7)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "b7582ba4-45ef-4780-8f28-dab811685966")
	)
	(gr_line
		(start 216.5 25.2)
		(end 221.585872 25.2)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "7a419a36-b60d-4d68-924e-ad0653789d7b")
	)
	(gr_line
		(start 219.3 50)
		(end 218 50)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "55a1f04a-440e-4a84-a3d8-61d8b7ef6aca")
	)
	(gr_line
		(start 219.3 50)
		(end 219.3 51.3)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "4089934a-fe21-4f3f-b963-3036072b9f54")
	)
	(gr_line
		(start 219.3 55.9)
		(end 218 55.9)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "4fee9b6a-50b9-4342-827e-5972fbbbd6ee")
	)
	(gr_line
		(start 219.3 55.9)
		(end 219.3 54.6)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "432e890e-22a7-4242-b560-35ba157c53bf")
	)
	(gr_arc
		(start 221.585872 17.2)
		(mid 221.939425 17.346446)
		(end 222.085872 17.7)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "d803be80-35ba-433d-bb6f-40809ae9052a")
	)
	(gr_line
		(start 222.085872 17.7)
		(end 222.085872 24.7)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "2a6088de-6271-4bdd-919c-8fbe23382dc2")
	)
	(gr_arc
		(start 222.085872 24.7)
		(mid 221.939425 25.053553)
		(end 221.585872 25.2)
		(stroke
			(width 0.2)
			(type default)
		)
		(layer "F.SilkS")
		(uuid "778245a8-21f3-4cde-b261-8f9516364db7")
	)
	(gr_text "OFF"
		(at 180.5 18.3 0)
		(layer "F.SilkS")
		(uuid "feb37c6c-8b90-4791-8a27-f4643ee850c7")
		(effects
			(font
				(size 0.8 0.8)
				(thickness 0.12)
			)
			(justify left)
		)
	)
	(gr_text "D"
		(at 200.5 29.62 0)
		(layer "F.SilkS")
		(uuid "10ffdd33-8dce-487b-9896-647f53c5ba06")
		(effects
			(font
				(size 0.8 0.8)
				(thickness 0.12)
			)
		)
	)
	(gr_text "G"
		(at 201.5 29.62 0)
		(layer "F.SilkS")
		(uuid "6d295c25-10dc-4ceb-8ebe-b98ebc314e4b")
		(effects
			(font
				(size 0.8 0.8)
				(thickness 0.12)
			)
		)
	)
	(gr_text "C"
		(at 202.5 29.62 0)
		(layer "F.SilkS")
		(uuid "1115c57c-98c5-480b-bbf7-a0c32fa075a4")
		(effects
			(font
				(size 0.8 0.8)
				(thickness 0.12)
			)
		)
	)
	(gr_text "ON"
		(at 171 18.3 0)
		(layer "F.SilkS")
		(uuid "c08274d4-2c26-4aa8-816c-8a767f5cfa00")
		(effects
			(font
				(size 0.8 0.8)
				(thickness 0.12)
			)
			(justify right)
		)
	)
	(gr_text "CHRG"
		(at 220.217935 20.362311 0)
		(layer "F.SilkS" knockout)
		(uuid "8875c268-9985-4051-832c-f85367280db9")
		(effects
			(font
				(size 0.8 0.8)
				(thickness 0.16)
				(bold yes)
			)
		)
	)
	(gr_text "PLUG"
		(at 220.294125 24.362311 0)
		(layer "F.SilkS" knockout)
		(uuid "021413c5-27d0-45dc-805f-24017154a3f3")
		(effects
			(font
				(size 0.8 0.8)
				(thickness 0.16)
				(bold yes)
			)
		)
	)
	(gr_text "POWER"
		(at 175.75 34.047111 0)
		(layer "F.SilkS" knockout)
		(uuid "3e723a88-da62-4156-82ac-fadd5689060e")
		(effects
			(font
				(size 1 1)
				(thickness 0.2)
				(bold yes)
			)
		)
	)
	(gr_text "BATTERY"
		(at 199.71746 52.95 0)
		(layer "F.SilkS" knockout)
		(uuid "0a7056fc-0c0f-451d-8502-0d2fb4f7d02b")
		(effects
			(font
				(size 1 1)
				(thickness 0.2)
				(bold yes)
			)
		)
	)
	(gr_text "RESET"
		(at 199.83 18.402889 0)
		(layer "F.SilkS" knockout)
		(uuid "13047622-f527-46c1-b114-e4ea37bf1ea4")
		(effects
			(font
				(size 1 1)
				(thickness 0.2)
				(bold yes)
			)
		)
	)
	(gr_text "SWD"
		(at 201.5 37.247111 0)
		(layer "F.SilkS" knockout)
		(uuid "4588d270-e99a-487b-bc70-136ae291ff59")
		(effects
			(font
				(size 1 1)
				(thickness 0.2)
				(bold yes)
			)
		)
	)
	(gr_text "USB-C"
		(at 205.669841 25.647111 0)
		(layer "F.SilkS" knockout)
		(uuid "8cc98857-849e-4045-925f-eb88426441ae")
		(effects
			(font
				(size 1 1)
				(thickness 0.2)
				(bold yes)
			)
		)
	)
"""

s = BOARD.read_text()
assert GROUPS["c3d723d9"][0] not in s, "labels are already on this board"

for ref in HIDE:  # hide the printed part name
    i = s.index('(property "Reference" "%s"' % ref)
    j = s.index('(layer "F.SilkS")\n', i) + len('(layer "F.SilkS")\n')
    assert j - i < 150 and "(hide yes)" not in s[i:j + 20], ref
    s = s[:j] + "\t\t\t(hide yes)\n" + s[j:]

for group, ids in GROUPS.items():  # add the new items to the group of their part
    i = s.index('(uuid "%s' % group)
    j = s.index("(members ", i) + len("(members ")
    assert j - i < 120, group
    s = s[:j] + " ".join('"%s"' % u for u in ids) + " " + s[j:]

s = s.rstrip()
assert s.endswith(")")
BOARD.write_text(s[:-1] + ITEMS + ")\n")
print({"hidden names": len(HIDE), "groups": len(GROUPS), "new items": ITEMS.count("(uuid ")})
