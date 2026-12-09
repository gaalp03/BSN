# 09 - Top Gun: Maverick  |  music: Hensonn - Sahara (SoundCloud, official), drop 35.55s, 115 bpm
# source: Top Gun: Maverick official trailer (Dailymotion x882d20)
W_ = '/home/user/BSN/work/09_top_gun/'
SOURCES = {'a': dict(path=W_ + 'src/tg1.mp4')}
OUT = W_ + 'video_only.mp4'
MUSIC = W_ + 'music/sahara.wav'
DROP = 6.5
MSTART = 35.55 - DROP
P = 0.5217
B = [round(DROP + i * P, 3) for i in range(29)]
TEND = B[28]
A = 'auto'
JET = (4,)
SHOTS = [
    dict(t0=0.0, t1=2.0, src='a', ss=34.75, sp=0.8, cx=A, cls=JET, z=[(0, 1.0), (1, 1.08)], inn='none', pre=True),
    dict(t0=2.0, t1=3.6, src='a', ss=11.85, sp=0.8, cx=A, z=[(0, 1.0), (1, 1.06)], inn='soft', pre=True),
    dict(t0=3.6, t1=5.0, src='a', ss=84.59, sp=0.57, cx=.5, mode='fit', fitw=0.5, inn='soft', pre=True),
    dict(t0=5.0, t1=DROP, src='a', ss=62.42, sp=0.7, cx=A, z=[(0, 1.0), (1, 1.25)], inn='cut', pre=True),
    dict(t0=B[0], t1=B[2], src='a', ss=4.3, cx=A, cls=JET, mode='auto', inn='hit'),
    dict(t0=B[2], t1=B[3], src='a', ss=80.95, cx=A, mode='auto', inn='cut'),
    dict(t0=B[3], t1=B[4], src='a', ss=99.3, cx=A, inn='whip', dir=1),
    dict(t0=B[4], t1=B[5], src='a', ss=106.5, cx=A, cls=JET, mode='auto', inn='cut'),
    dict(t0=B[5], t1=B[6], src='a', ss=101.17, cx=A, cls=JET, mode='auto', inn='cut'),
    dict(t0=B[6], t1=B[7], src='a', ss=79.97, cx=A, inn='glitch'),
    dict(t0=B[7], t1=B[8], src='a', ss=107.35, cx=A, inn='cut'),
    dict(t0=B[8], t1=B[10], src='a', ss=109.85, cx=A, cls=JET, mode='auto', inn='zoomin'),
    dict(t0=B[10], t1=B[11], src='a', ss=90.93, sp=0.9, cx=A, cls=JET, mode='auto', inn='cut'),
    dict(t0=B[11], t1=B[12], src='a', ss=60.5, cx=A, inn='cut'),
    dict(t0=B[12], t1=B[14], src='a', ss=128.4, cx=A, cls=JET, mode='auto', inn='whip', dir=-1),
    dict(t0=B[14], t1=B[15], src='a', ss=83.6, cx=A, inn='cut'),
    dict(t0=B[15], t1=B[16], src='a', ss=38.45, cx=.5, mode='fit', fitw=0.5, inn='cut'),
    dict(t0=B[16], t1=B[17], src='a', ss=22.1, cx=A, cls=JET, mode='auto', inn='glitch'),
    dict(t0=B[17], t1=B[18], src='a', ss=91.45, cx=A, inn='cut'),
    dict(t0=B[18], t1=B[20], src='a', ss=104.7, cx=A, inn='cut'),
    dict(t0=B[20], t1=TEND, src='a', ss=117.0, sp=[(0, 0.9), (.1, 0.68), (1, 0.68)], cx=A, z=[(0, 1.0), (1, 1.06)], inn='hit'),
]
CAPS = [
    dict(t0=0.35, t1=DROP, lines=['Tanár: „Ez a', 'papírrepülő úgysem', 'repül messzire.”'], sizes=[78, 78, 78], y=1340),
    dict(t0=DROP, t1=B[20], lines=['A papírrepülőm:'], sizes=[100], y=330, pop=0.22),
    dict(t0=B[21], t1=TEND, lines=['Igazgatói figyelmeztető:', 'megérte.'], sizes=[74, 92], y=1480, pop=0.2),
]
FLASH = [(3.6, 0.2, 4), (5.0, 0.3, 5), (B[8], .3, 5), (B[21], .3, 6)]
PULSE = [(B[i], 0.022) for i in range(21, 28)] + [(B[i] + P / 2, 0.012) for i in range(0, 20, 2)]
LEAK = [(B[0] + 0.05, 0.5, (255, 190, 90)), (B[12], 0.45, (255, 150, 60)), (B[20] + 0.1, 0.6, (255, 180, 90))]
SHAKE = [(B[0], 16, 0.4), (B[8], 10, 0.3)]
GRADE = dict(
    pre=dict(sat=0.55, con=1.14, lift=(0, .02, .045), gain=(.88, .94, 1.0), bright=0.85),
    main=dict(sat=1.1, con=1.14, lift=(0, .02, .03), gain=(1.05, 1.0, .93), bright=1.02),
    vig=0.32)
FADEIN = 0.3
FADEOUT = 0.4
SFX = [('whoosh', DROP - 0.47, 0.85), ('impact', DROP - 0.02, 0.9), ('boom', DROP - 0.01, 0.8),
       ('glitch', B[6], 0.3), ('glitch', B[16], 0.3), ('whoosh', B[12] - 0.45, 0.4),
       ('whoosh', B[20] - 0.48, 0.4), ('impact', B[21] - 0.02, 0.5)]
MFADEIN = 0.2
MFADEOUT = 0.4
