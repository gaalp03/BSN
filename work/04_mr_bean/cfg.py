# 04 - Mr. Bean (The Exam)  |  music: LXNGVX - Montagem Mysterious Game (SoundCloud, official), drop 29.61s, 130 bpm
# source: "Mr Bean's BAD EXAM" - Mr Bean Official (Dailymotion x8aucy4), 120s-640s section in 1080p
W_ = '/home/user/BSN/work/04_mr_bean/'
SOURCES = {'e': dict(path=W_ + 'src/exam.mp4')}
OUT = W_ + 'video_only.mp4'
MUSIC = W_ + 'music/mysterious_game.wav'
DROP = 6.46
MSTART = 29.61 - DROP
P = 0.4617
B = [round(DROP + i * P, 3) for i in range(31)]
TEND = B[30]
A = 'auto'
SHOTS = [
    dict(t0=0.0, t1=2.3, src='e', ss=40.5, sp=0.85, cx=A, z=[(0, 1.0), (1, 1.06)], inn='none', pre=True),
    dict(t0=2.3, t1=4.15, src='e', ss=461.0, sp=0.8, cx=.5, z=[(0, 1.0), (1, 1.2)], inn='soft', pre=True),
    dict(t0=4.15, t1=DROP, src='e', ss=199.4, sp=0.8, cx=A, z=[(0, 1.0), (1, 1.15)], inn='cut', pre=True),
    dict(t0=B[0], t1=B[2], src='e', ss=360.0, cx=A, pick='right', inn='hit'),
    dict(t0=B[2], t1=B[4], src='e', ss=257.0, cx=A, pick='right', inn='cut'),
    dict(t0=B[4], t1=B[5], src='e', ss=438.6, cx=.33, inn='zoomin'),
    dict(t0=B[5], t1=B[6], src='e', ss=221.5, cx=A, pick='right', inn='cut'),
    dict(t0=B[6], t1=B[8], src='e', ss=380.6, cx=A, pick='right', inn='whip', dir=1),
    dict(t0=B[8], t1=B[9], src='e', ss=279.2, cx=A, pick='right', inn='cut'),
    dict(t0=B[9], t1=B[10], src='e', ss=227.5, cx=A, inn='glitch'),
    dict(t0=B[10], t1=B[12], src='e', ss=150.2, cx=A, inn='cut'),
    dict(t0=B[12], t1=B[13], src='e', ss=265.5, cx=A, pick='right', inn='cut'),
    dict(t0=B[13], t1=B[14], src='e', ss=205.0, cx=A, inn='cut'),
    dict(t0=B[14], t1=B[16], src='e', ss=23.5, cx=A, pick='right', inn='zoomin'),
    dict(t0=B[16], t1=B[17], src='e', ss=299.5, cx=A, pick='right', inn='cut'),
    dict(t0=B[17], t1=B[18], src='e', ss=364.5, cx=A, pick='right', inn='cut'),
    dict(t0=B[18], t1=B[20], src='e', ss=231.0, cx=A, inn='whip', dir=-1),
    dict(t0=B[20], t1=B[21], src='e', ss=440.6, cx=.33, inn='glitch'),
    dict(t0=B[21], t1=B[22], src='e', ss=249.0, cx=A, inn='cut'),
    dict(t0=B[22], t1=B[24], src='e', ss=34.2, cx=A, inn='cut'),
    dict(t0=B[24], t1=TEND, src='e', ss=384.0, sp=[(0, 0.9), (.1, 0.5), (1, 0.5)], cx=A, pick='right', z=[(0, 1.0), (1, 1.12)], inn='hit'),
]
CAPS = [
    dict(t0=0.35, t1=DROP, lines=['Amikor a témazárón', 'meglátod az első', 'feladatot:'], sizes=[78, 78, 78], y=1340),
    dict(t0=DROP, t1=B[24], lines=['Én a következő', '45 percben:'], sizes=[92, 92], y=330, pop=0.22),
    dict(t0=B[25], t1=TEND, lines=['Eredmény: 1-es'], sizes=[110], y=1480, pop=0.3),
]
FLASH = [(2.3, 0.2, 4), (4.15, 0.25, 5), (B[25], 0.35, 6)]
PULSE = [(B[i], 0.02) for i in range(26, 30)] + [(B[i] + P / 2, 0.012) for i in range(0, 24, 2)]
LEAK = [(B[0] + 0.05, 0.45, (255, 200, 90)), (B[10], 0.4, (255, 150, 200)), (B[24] + 0.1, 0.5, (255, 190, 90))]
SHAKE = [(B[25], 12, 0.3)]
GRADE = dict(
    pre=dict(sat=0.6, con=1.1, lift=(0, .02, .035), gain=(.9, .95, 1.0), bright=0.88),
    main=dict(sat=1.15, con=1.12, lift=(0, .01, .01), gain=(1.04, 1.0, .95), bright=1.03),
    vig=0.3)
FADEIN = 0.3
FADEOUT = 0.35
SFX = [('whoosh', DROP - 0.47, 0.8), ('impact', DROP - 0.02, 0.85), ('boom', DROP - 0.01, 0.6),
       ('riser', DROP - 1.25, 0.3), ('glitch', B[9], 0.3), ('glitch', B[20], 0.3),
       ('whoosh', B[24] - 0.48, 0.4), ('impact', B[25] - 0.02, 0.6), ('tape', B[24] - 0.02, 0.5)]
MFADEIN = 0.15
MFADEOUT = 0.35
