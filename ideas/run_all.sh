#!/bin/sh
# Research vectors, Job B: run every script and write every output (made-up songs only).
cd "$(dirname "$0")" && for f in open_load one_page_check kinds_by_modes the_ear_check the_frame_check the_beat_check pipeline the_lines_check found_lines the_return shared_song signed_ends arrow_check online_signs commit_by_chance instrument_join joint_read question9 listen one_instrument one_way_frame the_return_cents return_cents_downstream the_return_cents_noise the_return_snapped the_return_revised long_sign_revisions long_sign_pulse the_cut_after the_cut_after_tempo the_beat_window the_beat_window_sung kind_width_drift commit_by_margin ear_and_account audit_one_page; do
  ( [ -f $f.sh ] && sh $f.sh || python3 $f.py ) > $f.txt || { echo "FAILED: $f"; exit 1; }; echo "ok: $f.txt"; done
