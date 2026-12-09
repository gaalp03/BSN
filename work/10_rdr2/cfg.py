# 10 - Red Dead Redemption 2 (Arthur Morgan, emotional)  |  music: VØJ & Narvent - Memory Reboot (SoundCloud, official)
# drop after the silence at 153.45s, 162.6 bpm (cuts every 2 beats = 0.738 s)
# sources (Dailymotion): RDR2 trailer #2 (x62ddup), debut trailer (x4y9x0a), official launch trailer 4K (x6vp15t)
W_ = '/home/user/BSN/work/10_rdr2/'
SOURCES = {
    't2': dict(path=W_ + 'src/trailer2.mp4'),
    'd': dict(path=W_ + 'src/debut.mp4'),
    'l': dict(path=W_ + 'src/launch4k.mp4', crop=(3840, 1716, 0, 222)),
}
OUT = W_ + 'video_only.mp4'
MUSIC = W_ + 'music/memory_reboot.wav'
DROP = 6.5
MSTART = 153.447 - DROP
P = 0.3690
K = [round(DROP + i * 2 * P, 3) for i in range(21)]
TEND = K[20]
A = 'auto'
SHOTS = [
    dict(t0=0.0, t1=2.2, src='d', ss=13.0, sp=0.8, cx=.5, z=[(0, 1.0), (1, 1.08)], inn='none', pre=True),
    dict(t0=2.2, t1=4.0, src='d', ss=18.0, sp=0.8, cx=.5, z=[(0, 1.0), (1, 1.06)], inn='soft', pre=True),
    dict(t0=4.0, t1=5.4, src='l', ss=12.05, sp=0.65, cx=A, z=[(0, 1.0), (1, 1.06)], inn='soft', pre=True),
    dict(t0=5.4, t1=DROP, src='d', ss=23.0, sp=0.7, cx=.5, z=[(0, 1.0), (1, 1.2)], inn='cut', pre=True),
    dict(t0=K[0], t1=K[2], src='l', ss=13.1, sp=0.8, cx=A, mode='auto', inn='hit'),
    dict(t0=K[2], t1=K[3], src='t2', ss=46.3, cx=A, mode='auto', inn='cut'),
    dict(t0=K[3], t1=K[4], src='d', ss=30.6, cx=A, cls=(17, 0), inn='soft'),
    dict(t0=K[4], t1=K[5], src='t2', ss=64.85, cx=A, inn='cut'),
    dict(t0=K[5], t1=K[6], src='l', ss=20.4, cx=A, inn='cut'),
    dict(t0=K[6], t1=K[7], src='t2', ss=18.1, cx=A, mode='auto', inn='soft'),
    dict(t0=K[7], t1=K[8], src='d', ss=35.65, cx=.5, inn='cut'),
    dict(t0=K[8], t1=K[9], src='t2', ss=69.8, cx=A, inn='cut'),
    dict(t0=K[9], t1=K[10], src='l', ss=10.05, cx=A, cls=(17, 0), mode='auto', inn='soft'),
    dict(t0=K[10], t1=K[11], src='l', ss=29.75, cx=A, mode='auto', inn='cut'),
    dict(t0=K[11], t1=K[12], src='t2', ss=50.55, cx=A, inn='cut'),
    dict(t0=K[12], t1=K[13], src='d', ss=15.1, cx=.5, inn='soft'),
    dict(t0=K[13], t1=K[14], src='t2', ss=74.15, cx=A, mode='auto', inn='cut'),
    dict(t0=K[14], t1=K[15], src='l', ss=42.55, cx=A, mode='auto', inn='cut'),
    dict(t0=K[15], t1=K[16], src='t2', ss=28.9, cx=A, mode='auto', inn='soft'),
    dict(t0=K[16], t1=TEND, src='t2', ss=35.02, sp=[(0, 0.8), (.1, 0.48), (1, 0.48)], cx=A, z=[(0, 1.0), (1, 1.08)], inn='hit'),
]
CAPS = [
    dict(t0=0.35, t1=DROP, lines=['Amikor rájössz, hogy', 'holnap vége a', 'nyári szünetnek:'], sizes=[76, 76, 76], y=1340),
    dict(t0=DROP, t1=K[16], lines=['Én, visszagondolva', 'a nyárra:'], sizes=[88, 88], y=330, pop=0.2),
    dict(t0=K[17], t1=TEND, lines=['Viszlát, nyár.'], sizes=[110], y=1480, pop=0.15),
]
FLASH = [(5.4, 0.25, 5), (K[16], .3, 6)]
PULSE = [(K[i], 0.015) for i in range(17, 20)]
LEAK = [(K[0] + 0.1, 0.7, (255, 170, 80)), (K[6], 0.5, (255, 150, 70)), (K[12], 0.5, (255, 190, 110)), (K[16] + 0.1, 0.7, (255, 160, 80))]
GRADE = dict(
    pre=dict(sat=0.6, con=1.1, lift=(0, .02, .035), gain=(.92, .95, 1.0), bright=0.86),
    main=dict(sat=1.02, con=1.1, lift=(0.01, .015, .02), gain=(1.06, 1.0, .9), bright=1.02),
    vig=0.38)
FADEIN = 0.35
FADEOUT = 0.6
SFX = [('whoosh', DROP - 0.47, 0.7), ('impact', DROP - 0.02, 0.6), ('boom', DROP - 0.01, 0.6),
       ('whoosh', K[16] - 0.48, 0.35)]
MFADEIN = 0.4
MFADEOUT = 0.7
