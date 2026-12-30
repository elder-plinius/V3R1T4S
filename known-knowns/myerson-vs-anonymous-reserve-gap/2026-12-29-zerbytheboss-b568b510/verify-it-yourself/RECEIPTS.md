Verified exact rational OPT: 108154841521/50000000000 = [2.163096830420000, 2.163096830420000]
Verified outward-rounded AR(v_1) in [0.99998298271588931727, 0.99998298271588931728] (< 1.0)
Verified outward-rounded AR(v_2) in [0.99998379663268585791, 0.99998379663268585791] (< 1.0)
Verified outward-rounded AR(v_3) in [0.99999527041084986052, 0.99999527041084986052] (< 1.0)
Verified outward-rounded AR(v_4) in [0.99985982829526882354, 0.99985982829526882354] (< 1.0)
Verified limiting endpoint lim_{r->inf} AR(r) = 1.0 (from Tri(inf) r/(r+1))
Verified witness r=1,000,000: AR(10^6) = 1000000/1000001 (0.999999000001)
Regression test (r=1,000,000): AR(10^6)=0.999999000001 > old finite-only max 99999527041095892521/100000000000000000000 -> old ratio 2.163107 rejected (OK)
Verified certified OPT / sup_{r>=0} AR(r) >= 2.16309683042 >= 2.16000000000
Regression test (truncated 20-decimal bounds): all 4 prior truncated AR(v_i) values rejected (OK)
PASS
PASS
