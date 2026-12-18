# Torch swing (T-766)

- Attack: Torch_Attack02 (trimmed 0.10-0.48) then Torch_Combo05_1 (AttackPlan.TorchSteps = 2). A third press restarts at step 0. Windup, active, recovery and stamina are unchanged.
- Damage: base 2.5 (WeaponLoadout.TorchDamage), step 1 is 2.875 (1.15 follow-up). Fist jab is 5.
- Hit effect (TorchHitFx, only on a landed Hit or Kill, torch lit; none on miss, block, parry or a snuffed torch):
  - Embers: 12 (step 0) / 16 (step 1), life 0.55 s, speed 1.5-3.5 / 2-4.5, size 0.03-0.06, gravity 0.6, orange to red.
  - Flash: one point light 0.15 m along the normal, colour (1, 0.62, 0.25), intensity 3.5 / 5.0, range 4 / 5, linear fade over 0.12 s, no shadows, replaced by a new hit, skipped when 4 lights are active.
  - Flare (TorchFireView.Flare): flame rate x2 and size x1.4 for 0.25 s, ease back over 0.15 s, 6-particle burst, torch light x1.3 for 0.2 s, flame particles capped at 40.
  - At most 2 ember bursts alive per player; the oldest is destroyed.
- Not built: puff and smoke wisps, audio cues (no clips yet), scorch.
- Co-op: TorchHitFx is per player.
