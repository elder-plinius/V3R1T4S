Verified exact rational OPT: 108154841521/50000000000 = [2.163096830420000, 2.163096830420000]
Verified outward-rounded AR(v_1) in [0.999982982715889, 0.999982982715889] (< 1.0)
Verified outward-rounded AR(v_2) in [0.999983796632686, 0.999983796632686] (< 1.0)
Verified outward-rounded AR(v_3) in [0.999995270410850, 0.999995270410850] (< 1.0)
Verified outward-rounded AR(v_4) in [0.999859828295269, 0.999859828295269] (< 1.0)
Verified limiting endpoint lim_{r->inf} AR(r) = 1.0 (from Tri(inf) r/(r+1))
Verified witness r=1,000,000: AR(10^6) = 1000000/1000001 (0.999999000001)
Regression test (r=1,000,000): AR(10^6)=0.999999000001 > old finite-only max 99999527041095892521/100000000000000000000 -> old ratio 2.163107 rejected (OK)
Verified certified OPT / sup_{r>=0} AR(r) >= 2.16309683042 >= 2.16000000000
PASS
