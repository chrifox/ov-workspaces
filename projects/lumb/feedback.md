# Feedback

## FB-001 2026-11-18 be6884435e28931dbebd1b0dc15cb6f9734610f4
Foundation is in, happy with character movement. Before continuing with features I want to make sure we have something more to look at when testing. Character body mesh/model, simple humanoid form is fine for now. Flat plain is hard to see so some simple shapes in the scene would help visually identify character movement and commands. I want to revise the controls also. Create some tasks for monkeys to outline to starting abilities and actions a character can take as well as the controls. We will add controller support later but it is important for now that things are considered more and planned out before we get carried away.
Addressed: addressed

## FB-002 2026-11-18 96511f369c7e76917540b134ef870b19277e762b
ok

## FB-003 2026-11-18 12b29c61fedba2a969ef359bb264a1dedb5c2d69
sprint should persist until player releases key (later running out of stamina will also prevent sprinting)
crouch not working
add a dodge/roll
Handed to overseer
Addressed: addressed

## FB-004 2026-11-18 805d93b26bbb26b8e57df76ae831c4987489906b
ok

## FB-005 2026-11-20 0f306f8a4cd9f646a2d8f3c96414d678375f992a
ok

## FB-006 2026-11-20 06ff28607e0edd363bb05e1adc8138ac6ba068d9
ok

## FB-007 2026-11-20 9100f11b19650159a6e87b8931cbeb8cf8d906cb
ok

## FB-008 2026-11-21 385cd79a7fed262b4c7d64367564bbc22d476701
review animations, testable demo not ready
missing/unfinished:
roll animations not playing correctly/fully
crouch mode should be toggled off when player jumps
combat test - attack, block, parry
visible health "mana" and stamina bars
pickup sword and shield (for demo can be auto equipped, inventory is not in scope)
need button to reset enemies and button to set the "active|inactive"
Handed to overseer
Addressed: addressed

## FB-009 2026-11-21 da39856c500a63f151d359d7da83d27269eee2ea
Issues found in testing

1. No full reset or revive after death. Reset must restore everything on the player: health, mana, stamina and state. Today there is no way back from death except reloading.
2. Dead player stays controllable. At health 0 the player must not be able to move or control their character at all. Enemies must stop attacking and drop to idle.
3. Sandbox instructions are hard to read. Move them into a solid window and add an on/off toggle, bound to F1 if that key is free.
4. Reset key binding. Change Ctrl+F5 to plain F5.
5. Attack and block animations look wrong. The character appears to swing a leg instead of the arm or weapon.
6. Weapon and shield don't appear on the player model. They don't show when picked up or equipped.
7. Roll animation still doesn't play in full. It reads as a dive, not a roll. Jump back looks fine. T-085 was meant to fix this.
8. Missing crosshair. Combat and item pickup need a small, hollow, pale white ring at screen centre. An item is targeted when the ring is over it, and it is only pickable then.

Suggested follow-ups: one ticket per item above. Items 5–7 are animation and rig issues and may share a root cause (wrong bone or avatar mask on upper-body layers), so I'd check that before splitting them.
Handed to overseer
Addressed: addressed

## FB-010 2026-11-21 ca3684739bb1db68a15fe3386d590601e7bfa4c6
Issues found in testing

1. Sword and shield assets I added are not being used, so the weapon and shield placement on the character is also wrong.
2. Remove "heavy attack" and all references to it.
3. Still no way to pause enemies. Add a button to turn enemy AI on and off (F2 if free) and list it in the Controls window.
4. On death the correct player animation does not play, the player clips through the floor, and never returns to normal, even after a full reset.
5. Remove the "Reset enemies" and "Enemies: ON" on-screen buttons; control these via inputs instead.
6. Position the player bars top left, with a gap from where the previous controls were.
7. Creatures need visible health bars floating above them. When killed they should go idle (death animations come later).
8. Only one reset key: keep F5. R will be used for something else later.
9. Remove the description from the RMB block in the Controls window.
10. Add a "Controls" heading to the Controls window and separate player game controls from debug controls, player controls first.
Handed to overseer
Addressed: addressed

## FB-011 2026-11-21 8793c8e813d539bea148b5a6a37966fa77c26eb4
player bars are not at the top of the screen
monster health bars should always face the screen (player should not see the back or any other angle of them)
start with monster AI off
attack and block animations still look wrong, they lift the left left (maybe combat animations need to be investigated, possible monkey task)
sword and shield look transparent in world and cannot be picked up
after rolling in crouch mode player briefly stands up - check crouch mode is active throughout (this will matter when sneaking is implemented)
attacking (LMB) or blocking (RMB) in crouch should turn it off
can't verify combat animations with weapon/shield due to them not being accessible
hitting monsters should deal damage to them (hitboxes/collision may need polish)
add esc to pause game (open window heading "Paused" with a button to "Resume")
Handed to overseer
Addressed: addressed

## FB-012 2026-11-21 fd11174ba15eb166caf04cefd42c719ab1e12ddd
player bars should stay left aligned
monster bars are facing the wrong camera
Handed to overseer
Addressed: addressed
## FB-013 2026-11-21 e2d68f8df5c1941d452c6d3de7a29aa27481e062
need a screen overlay for pause/death screens
on death show screen overlay with Text "YOU DIED" and a button to "Revive" which resets the scene (same as the f5 button) - center the text and button
pausing (esc) should show screen overlay, with current window in front
while paused there should be no normal game action or input, no camera movement everything should be "frozen"
rename "Mouse orbit" in controls to Mouse | control camera, place " | " in between all other controls to separate input from action
resetting/reviving should set player animation back to default
player needs a way to sheath/unsheathe equipped weapons/shield - they can just be hidden/shown for now, use "x" for key
hitting monsters isn't working (healthbars don't change)
player stamina should deplete whilst sprinting and running out should stop the sprint (revert to walking)
need an "in cmobat/out of combat mechanic) when out of combat player health slowly regenerates
initial load and "Resume" causes a strange player animation (looks like beginning of falling animation)
player should collide with enemies/other creatures & NPCs
player should be able to look directly up (keep camera above ground but move it close to player if needed to look up higher)
Handed to overseer
Addressed: addressed

## FB-014 2026-11-22 6b47539d24c920df4d5b144080c99c9053864f38
Fixes needed (lumb):

1. Pointer lock: On game start, lock the cursor to the game window and use it for camera control. Esc releases the lock so the cursor can move (e.g. to use the pause menu). Clicking back into the game re-locks it.
2. Enemy collision: The player currently walks through enemies. Player and enemies should block each other, like solid bodies.
3. X key: Pressing X hides the held/equipped weapon and shield (the items in the hand sockets), but they stay visible. Pressing X again shows them.
4. Damage: Attacks with the sword and with fists still deal no damage to monsters. Reproduce by attacking an adjacent monster. Expected: the monster loses health and dies at 0. Check that the hit detection runs during the attack animation and that the monster's health actually decreases.
5. Death screen: The "YOU DIED" text should stay red at all times. Remove its hover colour change.
6. Buttons: On the pause menu, the Resume button looks faded next to the Revive button on the death screen. They should use the same style (same colour, opacity and hover state).
7. Target lock-on (new feature):
   - Tab toggles targeting. When on, it selects the nearest monster in front of or near the player, and when off it clears the target.
   - A triangle marker floats above the targeted monster's head.
   - While targeted, the camera stays focused on the target so the player can attack easily. The player can still move around it.
   - While targeted, attacking turns the player to face the target first.
   - When the target dies or moves out of range, remove the marker, clear the target and release the camera focus.
Handed to overseer
Addressed: addressed

## FB-015 2026-11-22 8ddaa91002f098d9af4e3b629ee679186c0a2788
attacks/hits are still not working, create a monkey ticket to investigate this (this should be done first)
while locked keep player facing target, moving forward/backwards only changes distance between player and target but keeps model facing target
Resume button still looks faded (maybe the overlay is being put over the top of it?)
when multiple targets nearby the one chosen should be determined by crosshair so player can select targets more easily
monsters should collide with/pathfind around (or over if possible) objects in the world
player should not be able to "move" monsters by walking into them, player should be moved by monsters instead
when player is dead lock the mouse camera controls, allow instead use of A/D keys to turn left and right but lock vertical angle to the default
Handed to overseer
Addressed: addressed

## FB-016 2026-11-22 cffc9f3902901d23b4da6c4f88ec68697326f1f8
ok

## FB-017 2026-11-22 e445b8bca209c89b9e31bb3e7f8fd4ce8cd41758
monsters should not be able to damage each other, only the player
rolling should behave like a dodge, player should have some "invincibility" frames during the roll, also roll should be a bit slower
"jump back" currently move too far back, make more realistic
Handed to overseer
Addressed: addressed
## FB-018 2026-11-22 c1103bfb6498670041558cf838c009ae717a2746
Bugs and warnings
1. CombatAnimations shows animation import warnings. Open Import Messages in the Animation Import Settings and fix whatever it lists.
2. A new grey bar in the top left is hidden behind other bars. It needs to be identified, given a purpose and moved.

Missing content
3. The boss has no asset. Use the skeleton monster as a stand-in for now.
4. There is no gear, so the player can't parry. Add a chest holding a sword and shield. Interacting with it opens it and auto-equips everything.
5. There are no mobs to level against before the boss. Add one area per type, in this order: foxes, then spiders, then skeletons, then the boss. Give each mob a placeholder XP value. The player must gain at least one level before the boss fight.

UX
6. The player isn't told about the new behaviours, such as how to recover in the boss fight. Add on-screen instructions or prompts.
7. It's unclear whether there is a new menu or interface, or how to open it. Every control needs to be listed in the F1 menu.
8. If there is an XP bar, it should be fixed to the top of the screen and span the full width.

Question for you
- Is the grey bar perhaps the XP bar? If so, items 2 and 8 are the same fix.
Handed to overseer
Addressed: addressed

## FB-019 2026-11-22 839615bc440a44b3c7dbfef1c7e5446d1b9e4e6b
Combat and camera
- Boss camera: when the player gets too close to the boss, the boss fills the screen and the player can't see what's happening. The camera needs to handle close contact with large enemies.
- Parry readability: parrying is hard to read, mostly because of the models and animations. The enemy telegraph and the parry timing aren't clear enough, which will be a problem for testers.

Enemy AI and targeting
- Perception:
  - Mobs should have a field of vision and a perception range. Crouching and sneaking should reduce how easily they notice the player.
  - Mobs need a proper aggro state instead of reacting from range with no awareness. At the moment they behave erratically.
- Target lock: auto-target when a mob becomes aggro'd on the player, and make Tab only switch between targets. This needs design thought and depends on the perception/aggro work.

Area
- Remove placeholders (must do before the demo): remove the random placeholder shapes (cylinders and balls) from the demo area.
- Area boundary (must do before the demo): add a boundary so the player can't run outside the area, with clear visual distinction between each subarea for early testing.
- Natural look (nice to have): make the area feel more natural and organic for the P1 demo.

Assets
- Chest: find a good chest asset with open and close animations.
- Loot pile: find a loot pile asset.

Systems for the demo
- Attributes: attribute points should update real player stats. At the moment they only change the numbers on the character screen. Superseded by the passive tree (D-159).
- Skills: skills need real descriptions and should do something in the demo. Ember Touch alone is enough for now, and it can heal the player for a mana cost.
Handed to overseer
Addressed: addressed
## FB-020 2026-11-24 eb9b51123ae8e129f7adf3a3889ffdc4fccb429c
ok
Addressed: addressed (no action)

## FB-021 2026-11-25 a53e27507e5fc0af5e1215a1d5df41b78699b3e1
ok
Addressed: addressed (no action)


## 2026-11-27 restoration work (uncommitted in repo lumb, uncompiled)
Code for T-277, T-306, T-307, T-308 (no save), T-310 (no save) and T-311 is committed in lumb (d447656, 933d8c3) but not compiled or run. Those tickets are in draft as records; T-315 verifies and closes them.
## FB-022 2026-11-27 0b267082a959a68de81171b8d47b252add031f64
area is too dark to see, need to adjust ambient light to be visible in dark state - lightened state is fine after restoring some spiders
Addressed: addressed
## FB-023 2026-11-28 1e2c98aa8881a0a94d1e3b8793c150f80a53c20c
ok

## FB-024 2026-11-29 89314ba6166d725b8efa5df629581afefc41fe25
ok

## FB-025 2026-12-02 d8ed71eb04c089c129558cd7cce7196f678e16af
ok

## FB-026 2026-12-02 0dc57c1a82801e9974202e0fb1a589994ec7679b
ok

## FB-027 2026-12-03 6139cb88a589520167aacdf00ec7192b13e229df
ok

## FB-028 2026-12-03 d8cd6daba76b01784b59cb1372da17e9b385e636
1 characters button disabled if no characters
2 no model show if no characters or none selected
3 move "made with unity" to left side (center under menu items)
4 character menu default animation should be the same as idle animation
5 controls should have tabs for keyboard (default) and controller mappings
6 background has used the wrong image - use http://localhost:5173/api/p/lumb/concept/main_menu_main_menu_bg_002.png (replace current in project) - later we will build a real 3d scene instead of flat image - if this is already done please advise before starting work
7 don't show tutorials or HUD during intro, fade in once player lands into game
8 after clicking start we need a character creation screen, same layout as main menu model on the right (spinnable) menu items can just have male|female for now
9 UI needs reworking to use the new concept art (check UI HUD concept art and rework all)
10 the "Why do you walk?" intro needs work, it lacks depth and meaning - important to get game intent across here early as it will sink or swim the game if it's weak or shit (also allow cursor to click options not just keyboard selection)
11 remove enter hotkey from dev input - use only / to open commands
12 seeing "pop-ip" on scene items
13 no clear sense of direction at the start, need some sort of compass mechanic or "pull" that gently guides the player without making them feel railroaded, it says "follow the guide up the road" but I don't see her or the road so it's unclear
14 guide holding something giant I think, probably her staff - new models for her and staff
15 for choices use different keys for options not e for all, difficult to aim at the one you want - I propose "q" for dark option or an onscreen UI that can be clicked, refer to point 9
16 crouch doesn't get under the rock -_- probably need to build some real scenery in for this one, lot of placeholder stuff still atm
Handed to overseer
Addressed: addressed

## FB-029 2026-12-04 1701367f6b3f06efd05764dc6b34a27a1fbf0d71
ok

## FB-030 2026-12-04 510fc90c2184d7beef09763afe778dbdf0318447
ok

## FB-031 2026-12-04 7ede98a4c30d7671276f46f9cafc4b625f087314
ok

## FB-032 2026-12-04 f94d0ba1d481f161adc1d9d74bd422b9e922931e
ok

## FB-033 2026-12-05 79551ec6dd68619bbb70f7f6b7d17b19479b08e3
ok

## FB-034 2026-12-06 a3479c74e7fc51ad4a355f467e0f9211db2ccba4
ok

## FB-035 2026-12-06 010811907c371028a4b538d1186f9aace07ac730
ok

## FB-036 2026-12-07 0ac2f72f4366316764f530e6911b4de9c4eb9f5a
ok

## FB-037 2026-12-10 dcaae2d45bd0f83da81e660e81a116f7123dad1f
ok

## FB-038 2026-12-10 22b1b86dabcb397772b01169f3f8c3532655a1d4
ok

## FB-039 2026-12-10 0ab793f74c231052a6a2c9b14bb8f49cc01871d7
ok

## FB-040 2026-12-11 618b2b05399b356694534bb75bbbf9bc138a1d52
ok

## FB-041 2026-12-11 1a496c946c1eca313c3f6095d22b8102cfaa79e3
ok

## FB-042 2026-12-11 b0944412b69135d1c17a8116e41b54f8700ce83e
ok

## FB-043 2026-12-12 ef3ab523825d8fedaf6c2c0408b78d6a16eca060
ok

## FB-044 2026-12-12 0f6922150d20d67274516bfce77951c2b2601ae3
ok

## FB-045 2026-12-13 7257f0c13162f1161bbdf2f8008961248c0ed87d
ok

## FB-046 2026-12-14 7e5389e9a85dfcb50f296fc7ca6622998176a9fe
looks and feels bad still, arrow doesn't always fly, it should go from the players hand (right now it looks as though it comes from the camera)
doesn't seem to do any damage
fix and make better
Handed to overseer
## FB-047 2026-12-14 46ca77cfb26ee441c850a7b2596234b4c0925c72
ok

## FB-048 2026-12-14 89876dd64ab5d0e7327844b73cdb7b1a6e77f6a3
ok

## FB-049 2026-12-16 0bd9c186c18accb915d78bf84f19bd5d011c0b9d
ok

## FB-050 2026-12-16 90746d51db1cc43ad42b09f73f5a040359c5e0ca
ok

## FB-051 2026-12-16 d1ec14ed4faaeb3334044eaad156cad4f85a8d5b
ok

## FB-052 2026-12-18 ce8a16b5d6afc79459b5aa62dfbd6b006ffe0a60
ok

## FB-053 2026-12-18 65c9c865c6e82694d3117c574e909e296c3673a9
ok

