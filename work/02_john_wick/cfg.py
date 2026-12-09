# 02 - John Wick  |  music: KORDHELL - MURDER IN MY MIND (SoundCloud, official), drop 16.81s, 120 bpm
# sources: John Wick: Chapter 4 official trailers (Dailymotion x8igmjm 4K, x8febbv 1440p)
W_ = '/home/user/BSN/work/02_john_wick/'
SOURCES = {
    'a': dict(path=W_ + 'src/jw4_final.mp4'),      # 3840x1632
    'b': dict(path=W_ + 'src/jw4_trailer.mp4'),    # 2560x1088
}
OUT = W_ + 'video_only.mp4'
MUSIC = W_ + 'music/murder_in_my_mind.wav'
DROP = 6.0
MSTART = 16.81 - DROP
P = 0.5
B = [round(DROP + i * P, 3) for i in range(33)]
TEND = B[32]           # 22.0
A = 'auto'
SHOTS = [
    # pre-drop: quiet, cold, slow
    dict(t0=0.0, t1=2.0, src='b', ss=55.0, sp=0.55, cx=A, z=[(0, 1.0), (1, 1.08)], inn='none', pre=True),
    dict(t0=2.0, t1=3.5, src='b', ss=39.5, sp=0.7, cx=.5, z=[(0, 1.0), (1, 1.06)], inn='soft', pre=True),
    dict(t0=3.5, t1=5.0, src='b', ss=133.7, sp=0.8, cx=A, z=[(0, 1.02), (1, 1.1)], inn='soft', pre=True),
    dict(t0=5.0, t1=DROP, src='b', ss=120.27, sp=0.7, cx=.5, z=[(0, 1.0), (1, 1.25)], inn='cut', pre=True),
    # drop
    dict(t0=B[0], t1=B[2], src='a', ss=49.82, cx=A, inn='hit'),
    dict(t0=B[2], t1=B[4], src='a', ss=29.66, cx=A, mode='auto', inn='cut'),
    dict(t0=B[4], t1=B[5], src='a', ss=43.34, cx=A, mode='auto', inn='glitch'),
    dict(t0=B[5], t1=B[6], src='b', ss=99.09, sp=0.9, cx=A, mode='auto', inn='cut'),
    dict(t0=B[6], t1=B[8], src='a', ss=46.73, cx=A, mode='auto', inn='whip', dir=1),
    dict(t0=B[8], t1=B[9], src='b', ss=101.56, cx=A, mode='auto', inn='cut'),
    dict(t0=B[9], t1=B[10], src='a', ss=60.9, cx=A, inn='cut'),
    dict(t0=B[10], t1=B[12], src='a', ss=62.25, cx=A, mode='auto', inn='zoomin'),
    dict(t0=B[12], t1=B[14], src='a', ss=32.25, cx=A, inn='zoomin'),
    dict(t0=B[14], t1=B[15], src='b', ss=128.39, cx=A, inn='glitch'),
    dict(t0=B[15], t1=B[16], src='b', ss=102.23, cx=A, mode='auto', inn='cut'),
    dict(t0=B[16], t1=B[18], src='a', ss=55.6, cx=A, mode='auto', inn='cut'),
    dict(t0=B[18], t1=B[19], src='b', ss=136.14, cx=A, mode='auto', inn='whip', dir=-1),
    dict(t0=B[19], t1=B[20], src='a', ss=78.15, cx=A, mode='auto', inn='cut'),
    dict(t0=B[20], t1=B[22], src='b', ss=125.0, cx=A, mode='auto', inn='cut'),
    dict(t0=B[22], t1=B[24], src='a', ss=48.24, cx=A, inn='cut'),
    # held slow-mo close-up in the desert
    dict(t0=B[24], t1=TEND, src='a', ss=70.98, sp=[(0, 0.9), (.1, 0.5), (1, 0.5)], cx=A, z=[(0, 1.0), (1, 1.08)], inn='hit'),
]
CAPS = [
    dict(t0=0.35, t1=DROP, lines=['Amikor az öcsém', 'kitörölte a 300 órás', 'mentésemet:'], sizes=[74, 74, 74], y=1330),
    dict(t0=DROP, t1=B[24], lines=['Én:'], sizes=[150], y=330, pop=0.25),
    dict(t0=B[24] + 0.5, t1=TEND, lines=['Az öcsém azóta:', '…'], sizes=[96, 96], y=1450, pop=0.2),
]
FLASH = [(5.0, 0.25, 5), (5.5, 0.3, 5), (B[12], .3, 5), (B[20], .3, 5)]
PULSE = [(B[i], 0.022) for i in range(25, 32)]
LEAK = [(B[0] + 0.05, 0.5, (255, 60, 40)), (B[10], 0.45, (255, 140, 60)), (B[24] + 0.1, 0.7, (255, 150, 70))]
SHAKE = [(B[16], 10, 0.3)]
GRADE = dict(
    pre=dict(sat=0.55, con=1.15, lift=(0, .02, .045), gain=(.86, .93, 1.0), bright=0.85),
    main=dict(sat=1.08, con=1.15, lift=(0, .02, .03), gain=(1.04, 1.0, .95), bright=1.0),
    vig=0.36)
FADEIN = 0.3
FADEOUT = 0.4
SFX = [('whoosh', DROP - 0.47, 0.8), ('impact', DROP - 0.02, 0.95), ('boom', DROP - 0.01, 0.75),
       ('riser', DROP - 1.25, 0.3), ('glitch', B[4], 0.35), ('glitch', B[14], 0.35),
       ('whoosh', B[24] - 0.48, 0.45), ('impact', B[24] - 0.02, 0.55)]
MFADEIN = 0.15
MFADEOUT = 0.5
