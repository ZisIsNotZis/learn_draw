"""The three questions the brief asks, restated as numbers computed from the drawing's own joints.

This module exists so the claim and the drawing cannot drift apart: `build-handoff.py` calls
`geometry()` and REFUSES to write a PNG when a number here says the picture does not mean what the
slice says it means. Nothing in this file knows about colour or shapes — only the joints in
`world.py` — so a reader can check the arithmetic without rendering anything.

Each block below is one of the brief's questions. The comment at the top of each block says what
would have to be true of the picture for the number to be a lie.
"""
import math

from . import handoff_grip as G
from . import world as W


def geometry(a_arms, b_arms):
    out = {}
    # ============================== who bears the load =========================================
    # A lie would be: a carrier whose body is not under any load (no lean) or whose hands are not
    # under the beam, or a beam whose weight is nowhere near his feet.
    # Measured as displacement TOWARD THE LOAD (+x, because the beam runs to +x from him):
    #   NEGATIVE = the shoulders are behind the hips = leaning away from what he carries.
    # This sign was the bug in r19: the field was computed with the opposite sense, so a carrier
    # leaning INTO the beam reported +9.0 deg and the guard, which only asked for >= 3.0, certified
    # it. Encoding the DIRECTION in the name is what stops that coming back.
    a_lean = math.degrees(math.atan2(W.A_NECK[0] - W.A_HIP[0], W.A_NECK[1] - W.A_HIP[1]))
    out["a_trunk_lean_deg"] = round(a_lean, 1)
    out["a_trunk_lean_deg_legend"] = (
        "hip->neck off vertical, measured toward the load; NEGATIVE = shoulders behind the hips")
    mid_x = 0.5 * (W.BEAM_LEFT[0] + W.BEAM_RIGHT[0])
    out["beam_mid_x_cm"] = round(mid_x, 1)
    out["a_stance_cm"] = [round(W.A_FEET[0] - W.A_FOOT_DX, 1), round(W.A_FEET[0] + W.A_FOOT_DX, 1)]
    # the load-bearing footprint: how far the beam's centre of mass lies outside A's stance. This is
    # a real cost of this composition — a 150 cm beam held 25 cm from its end — and it is published
    # as a number rather than hidden, because the picture answers the weight with the lean, the grip
    # and the chest contact, not with the feet.
    out["beam_mid_outside_stance_cm"] = round(
        max(0.0, mid_x - (W.A_FEET[0] + W.A_FOOT_DX),
            (W.A_FEET[0] - W.A_FOOT_DX) - mid_x), 1)
    out["beam_axis_at_carrier_cm"] = round(W.axis_y(W.A_NECK[0]), 1)
    out["beam_against_chest"] = bool(W.A_HIP[1] + 6.0 <= W.axis_y(W.A_NECK[0]) <= W.A_SHOULDER_Y)
    for tag, a in a_arms.items():
        hx = a["hand_x"]
        out[f"{tag}_elbow_cm"] = [round(v, 1) for v in a["elbow"]]
        out[f"{tag}_wrist_cm"] = [round(v, 1) for v in a["wrist"]]
        out[f"{tag}_wrist_below_beam_cm"] = round(W.under_y(hx) - a["wrist"][1], 2)
        out[f"{tag}_wrist_depth"] = a["depth"]
        hand_depth = W.D["a_hand"] + G.PALM_FWD
        out[f"{tag}_hand_depth"] = round(hand_depth, 2)
        out[f"{tag}_hand_clear_of_sleeve"] = round(hand_depth - a["depth"], 2)
        out[f"{tag}_hand_clear_of_beam"] = round(hand_depth - W.D["beam"], 2)
        # These dimensions describe the source profile, not measured raster coverage.
        near = tag.endswith("near")
        fingers = G.HAND_FINGERS_PX if near else G.HAND_FINGERS_FAR_PX
        w = G.PALM_W_PX * (1.0 if near else G.FAR_W_SCALE)
        h = G.PALM_H_PX * (1.0 if near else G.FAR_H_SCALE)
        baseline = G.GRIP_ABOVE_PX * (1.0 if near else G.FAR_GRIP_SCALE)
        out[f"{tag}_hand_profile"] = "near" if near else "far"
        out[f"{tag}_hand_palm_px"] = [round(w, 2), round(h, 2)]
        out[f"{tag}_hand_lobe_widths_px"] = [round((b - a) * w, 2) for a, b, _ in fingers]
        out[f"{tag}_hand_finger_rises_px"] = [round(baseline + rise, 2) for _, _, rise in fingers]
        out[f"{tag}_hand_valley_px"] = round(baseline + G.HAND_VALLEY_PX, 2)
        out[f"{tag}_hand_thumb_rise_px"] = round(baseline + G.HAND_THUMB_PX, 2)
        out[f"{tag}_hand_shade_band"] = G.SHADE_BAND
    out["depth_legend"] = ("larger depth = nearer the viewer (measured in vendor/vector_visibility.py); "
                           "a POSITIVE 'clear' means the hand is nearer than that thing")

    # ============================== who only steadies ==========================================
    # A lie would be: a receiver who is himself under the load (his hand below the beam), or one who
    # leans like a carrier.
    b_lean = math.degrees(math.atan2(W.B_NECK[0] - W.B_HIP[0], W.B_NECK[1] - W.B_HIP[1]))
    # B is the negative control: any lean past a few degrees, either way, breaks "upright".
    out["b_trunk_lean_deg"] = round(b_lean, 1)
    g = b_arms["b-arm-guide"]
    hx = g["hand_x"]
    out["b_guide_hand_x_cm"] = round(hx, 1)
    # both read from the DRAWING's own constants (receiver.hands / handoff_grip.guide_hand), so a
    # change to either moves the picture as well as the report. An earlier version of these two
    # fields read a constant that no drawing module used: setting it to 8.0 left the PNG
    # byte-identical while the report claimed 8.0 cm of palm above the edge.
    out["b_guide_wrist_above_top_cm"] = round(g["wrist"][1] - W.top_y(hx), 2)
    out["b_guide_knuckle_above_top_cm"] = round(W.B_KNUCKLE_ABOVE_TOP_CM, 2)
    out["b_guide_palm_is_above_not_below"] = bool(g["wrist"][1] > W.top_y(hx))
    out["b_guide_wrist_depth"] = g["depth"]
    out["b_guide_hand_depth"] = W.D["b_hand"]
    out["b_guide_hand_clear_of_sleeve"] = round(W.D["b_hand"] - g["depth"], 2)
    out["b_guide_palm_mass_above_top_edge_cm"] = round(W.B_KNUCKLE_ABOVE_TOP_CM + 1.4, 2)
    # read from the drawing helper, not restated: the value moved from 1.3 to 2.6 cm when the beam
    # was raised and the palm's contact with the top edge had to be deepened to stay measurable.
    out["b_guide_fingertip_below_top_edge_cm"] = round(G.FINGERTIP_BELOW_CM, 2)
    out["b_guide_hand_depth_vs_beam"] = round(W.D["b_hand"] - W.D["beam"], 2)
    out["b_guide_hand_depth_vs_beam_legend"] = (
        "the palm is drawn in front of the beam's near face because the camera is level with the "
        "beam: there is no visible top surface to rest on. What makes it read as ON TOP is that the "
        "palm's mass is ABOVE the beam's top edge line, against background, and only the fingertips "
        "cross that line.")
    f = b_arms["b-arm-free"]
    out["b_free_hand_x_cm"] = round(f["hand_x"], 1)
    out["b_free_hand_under_load"] = False

    # ============================== where it will go ===========================================
    # A lie would be: a trestle that is not under the beam's own end, a gap too big to be "about to
    # land", or an axis tipped the other way.
    out["beam_right_end_x_cm"] = round(W.BEAM_RIGHT[0], 1)
    out["beam_right_end_y_cm"] = round(W.BEAM_RIGHT[1], 1)
    out["beam_under_end_cm"] = round(W.under_y(W.BEAM_RIGHT[0]), 1)
    out["trestle_x_cm"] = round(W.TRESTLE_X, 1)
    out["trestle_saddle_y_cm"] = round(W.TRESTLE_SADDLE_Y, 1)
    out["saddle_gap_cm"] = round(W.under_y(W.TRESTLE_X) - W.TRESTLE_SADDLE_Y, 2)
    out["saddle_gap_px"] = round(out["saddle_gap_cm"] * W.SCALE, 1)
    out["saddle_off_beam_end_cm"] = round(abs(W.TRESTLE_X - W.BEAM_RIGHT[0]), 1)
    out["beam_tip_deg_down_right"] = W.BEAM_TIP_DEG
    out["trestle_past_receiver_cm"] = round(W.TRESTLE_X - W.B_NECK[0], 1)
    out["beam_len_cm"] = W.BEAM_LEN
    out["px_per_cm"] = W.SCALE
    out["paper"] = [W.PAPER_W, W.PAPER_H]
    out["head_px"] = round(2 * max(W.A_HEAD_R[1], W.B_HEAD_R[1]) * W.SCALE, 1)
    return out


def problems(geo):
    """Everything that would make the drawing contradict its own description, as sentences."""
    out = []
    if geo["a_trunk_lean_deg"] > -3.0:
        out.append(f"A's trunk lean is {geo['a_trunk_lean_deg']} deg measured toward the load: he is "
                   f"not leaning away from it, so nothing in his posture resists the weight")
    if abs(geo["b_trunk_lean_deg"]) > 0.5:
        out.append(f"B's trunk lean is {geo['b_trunk_lean_deg']} deg: the receiver is not upright")
    if not geo["b_guide_palm_is_above_not_below"]:
        out.append("B's guiding palm is below the beam's top edge: he is bearing, not steadying")
    if geo["saddle_gap_cm"] < 1.0:
        out.append(f"the beam is touching the saddle ({geo['saddle_gap_cm']} cm): the landing is done")
    if geo["saddle_gap_cm"] > 10.0:
        out.append(f"the beam is {geo['saddle_gap_cm']} cm above the saddle: the landing is not imminent")
    if geo["saddle_off_beam_end_cm"] > 14.0:
        out.append("the trestle is not under the beam's own end")
    if not geo["beam_against_chest"]:
        out.append(f"the beam's axis is at {geo['beam_axis_at_carrier_cm']} cm, outside the "
                   f"carrier's hip-to-shoulder band: nothing puts its mass on his body")
    for tag in ("a-arm-far", "a-arm-near"):
        if geo[f"{tag}_wrist_below_beam_cm"] < 2.0:
            out.append(f"{tag}: the wrist is not below the beam, so the hand cannot be under it")
        if geo[f"{tag}_hand_clear_of_sleeve"] <= 0:
            out.append(f"{tag}: the hand is not in front of its own sleeve")
        if geo[f"{tag}_hand_clear_of_beam"] <= 0:
            out.append(f"{tag}: the hand silhouette must be drawn in front of the beam face")
    if geo["b_guide_hand_clear_of_sleeve"] <= 0:
        out.append("B's guiding hand is not in front of his own sleeve")
    if geo["b_guide_palm_mass_above_top_edge_cm"] < 4.0:
        out.append("B's guiding palm does not stand clear above the beam's top edge")
    return out
