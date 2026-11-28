"""PREDICTION_264.md: reads runs (arm.json, pool.json, the record) and writes a result json and a table.  python3 read_264.py OUT.json DIR:LYRIC ..."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import pop_read as PR
out = {}; rows = []
key = {'notes_a_bar': 'notes_a_bar_table', 'onsets_on_a_beat': 'onsets_on_a_beat', 'stress_off_the_beat': 'stress_off_the_beat', 'range': 'range', 'pitches': 'pitches', 'commonest': 'commonest', 'rhythm_again_in_sections': 'rhythm_again', 'figure_again_in_sections': 'figure_again'}
for a in sys.argv[2:]:
    D, n = a.rsplit(":", 1); A = json.load(open(D + '/arm.json')); P = json.load(open(D + '/pool.json')); R = json.load(open(D + f'/lyric{n}.song.json')); sp = R['spec']; nm = os.path.basename(D)
    assert P['pick']['fp'] == R['melody']['pick'] and sp.get('bar_memory') == 64.0 and sp.get('melisma_follow') and sp.get('no_leap_past_an_octave') and sp.get('pitch_ceiling') and sp.get('melisma_rate'), nm
    pm = P['pool']['median']; miss = [k for k, v in key.items() if not PR.met(k, pm[v])]
    second = A['share_drawn_fresh'] <= 0.076 and A['mend']['moved_notes_on_a_beat_chord_tone_share_after'] >= A['mend']['source_lines_notes_on_a_beat_chord_tone_share'] and A['sources']['rows']['drawn lines later sung again']['on_the_first_beat'] >= 0.40 and P['pool']['lines_beginning_after_their_bar_line'] <= 0.15 and P['pool']['builds'] >= 10
    six = P['pool']['K2_the_tables_way']['six_in_100']; ns = R['melody']['notes']; by = {}
    for x in ns: by.setdefault((x['sec'], x['line']), []).append(x)
    bs = 60.0 / R['bpm'] * 3; rr = sorted(sum(1 for x in v if x.get('melisma') != 'second') / ((max(x['on'] + x['dur'] for x in v) - min(x['on'] for x in v)) / 36.0 * bs) for v in by.values() if len(v) >= 4); sung_rate = rr[len(rr) // 2]
    ok = (not miss) and second and six >= 76.2 and A['read']['inside_the_voice'] and not A['read']['leap_past_an_octave_in_a_line']
    out[nm] = dict(seed=sp['seed'], bpm=R['bpm'], passes=bool(ok), figure_marks_missed_on_the_pool_median=miss, second_marks_met=bool(second), six_mark_share_tables_K2=six, six_mark_share_slot_K2=P['pool']['meeting_all_six_in_100'], meeting_each_in_100=P['pool']['meeting_in_100'], K2_met_tables_way=P['pool']['K2_the_tables_way']['met_in_100'], pool_median=pm, pool_builds=P['pool']['builds'], living=P['living']['builds'],
        rate=sp['melisma_rate'], rate_as_sung_in_the_pick=round(sung_rate, 3), share_as_sung=P['pool']['syllables_on_two_notes_share'], second_notes_in_the_pick=sum(1 for x in ns if x.get('melisma') == 'second'), slot_bars=P['pool']['K2_the_tables_way']['slot_bars'], slots=sp['slots'], pick=P['pick']['figs'], in_the_voice=A['read']['inside_the_voice'], leap=A['read']['leap_past_an_octave_in_a_line'],
        d16=P['pool']['different_bar_rhythms_in_a_sections_first_16_bars_median'], two_back=P['stages']['the pool']['two_bar_units_taking_the_rhythm_two_back'] if P.get('stages') else None, as_made=P['pool']['rhythm_again_on_the_notes_as_made_median'], deaths=A['deaths'])
    o = out[nm]; rows.append(f"| {nm} | {'pass' if ok else '**MISS**'} | {', '.join(miss) or 'none'} | {six} | {pm['notes_a_bar_table']} | {pm['rhythm_again']} | {pm['commonest']} | {pm['stress_off_the_beat']} | {o['rate']['syllables_a_second_at_the_slots']} ({o['rate']['third']}), sung {o['rate_as_sung_in_the_pick']} | {o['rate']['share_drawn']} of {o['rate']['quartiles']} | {o['second_notes_in_the_pick']} | {o['slot_bars']} | {o['d16']} | {o['pool_builds']} | {'in' if o['in_the_voice'] else 'OUT'}; {'LEAP' if o['leap'] else 'none'} |")
json.dump(out, open(sys.argv[1], 'w'), indent=1)
print("| Run | Bar | Figure marks missed | Six-mark share | K2 (table's) | K6 | K5 | K3 off | Rate at slots (third), as sung | Share drawn of | Second notes | Slot bars | Rhythms in 16 | Pool | Voice; leap |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"); print("\n".join(rows))
