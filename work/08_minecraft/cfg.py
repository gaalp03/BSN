# 08 - Minecraft  |  music: DVRST - Close Eyes (SoundCloud, official), drop 20.09s, ~130 bpm
# sources (Dailymotion): A Minecraft Movie final trailer 4K (x9fc0o0), teaser 4K (x956i4g)
W_ = '/home/user/BSN/work/08_minecraft/'
SOURCES = {'f': dict(path=W_ + 'src/final.mp4', crop=(3840, 2072, 0, 44)), 't': dict(path=W_ + 'src/teaser.mp4', crop=(3840, 2072, 0, 44))}
OUT = W_ + 'video_only.mp4'
MUSIC = W_ + 'music/close_eyes.wav'
DROP = 6.5
MSTART = 20.091 - DROP
P = 0.4627
B = [round(DROP + i * P, 3) for i in range(33)]
TEND = B[32]
A = 'auto'
SHOTS = [
    dict(t0=0.0, t1=2.3, src='t', ss=2.0, sp=0.8, cx=.5, z=[(0, 1.0), (1, 1.1)], inn='none', pre=True),
    dict(t0=2.3, t1=4.2, src='f', ss=38.82, sp=0.5, cx=A, z=[(0, 1.0), (1, 1.08)], inn='soft', pre=True),
    dict(t0=4.2, t1=5.5, src='f', ss=40.55, sp=0.8, cx=A, z=[(0, 1.0), (1, 1.1)], inn='soft', pre=True),
    dict(t0=5.5, t1=DROP, src='t', ss=28.4, sp=0.9, cx=A, z=[(0, 1.0), (1, 1.25)], inn='cut', pre=True),
    dict(t0=B[0], t1=B[2], src='t', ss=9.6, cx=.5, mode='fit', fitw=0.5, inn='hit'),
    dict(t0=B[2], t1=B[3], src='f', ss=10.4, cx=A, cls=(21, 15, 16, 18, 19), inn='cut'),
    dict(t0=B[3], t1=B[4], src='t', ss=20.8, cx=A, cls=(18, 19, 16), inn='cut'),
    dict(t0=B[4], t1=B[6], src='f', ss=32.75, cx=A, mode='auto', inn='whip', dir=1),
    dict(t0=B[6], t1=B[7], src='f', ss=85.4, cx=.5, inn='cut'),
    dict(t0=B[7], t1=B[8], src='f', ss=88.25, cx=.5, inn='glitch'),
    dict(t0=B[8], t1=B[10], src='t', ss=40.4, cx=A, inn='cut'),
    dict(t0=B[10], t1=B[11], src='f', ss=90.7, cx=.5, inn='cut'),
    dict(t0=B[11], t1=B[12], src='f', ss=107.95, cx=.5, inn='zoomin'),
    dict(t0=B[12], t1=B[14], src='f', ss=71.25, cx=.5, mode='fit', fitw=0.5, inn='cut'),
    dict(t0=B[14], t1=B[15], src='t', ss=35.95, cx=A, cls=(0, 21, 16, 18, 19), inn='cut'),
    dict(t0=B[15], t1=B[16], src='f', ss=94.45, cx=.5, inn='cut'),
    dict(t0=B[16], t1=B[18], src='f', ss=76.43, sp=0.9, cx=A, mode='auto', inn='whip', dir=-1),
    dict(t0=B[18], t1=B[19], src='t', ss=25.95, cx=.5, inn='cut'),
    dict(t0=B[19], t1=B[20], src='f', ss=81.47, sp=0.85, cx=A, inn='glitch'),
    dict(t0=B[20], t1=B[22], src='t', ss=32.82, cx=.5, mode='fit', fitw=0.5, inn='cut'),
    dict(t0=B[22], t1=B[23], src='f', ss=63.45, cx=A, inn='cut'),
    dict(t0=B[23], t1=B[24], src='f', ss=91.2, cx=A, inn='cut'),
    dict(t0=B[24], t1=TEND, src='t', ss=44.0, sp=[(0, 0.9), (.1, 0.62), (1, 0.62)], cx=A, z=[(0, 1.0), (1, 1.06)], inn='hit'),
]
CAPS = [
    dict(t0=0.35, t1=DROP, lines=['Anya: „Menj már ki', 'egy kicsit', 'a szabadba!”'], sizes=[78, 78, 78], y=1340),
    dict(t0=DROP, t1=B[24], lines=['Én a szabadban:'], sizes=[100], y=330, pop=0.22),
    dict(t0=B[25], t1=TEND, lines=['Friss levegő:', 'kipipálva.'], sizes=[92, 92], y=1480, pop=0.2),
]
FLASH = [(2.3, 0.2, 4), (5.5, 0.3, 5), (B[8], .3, 5), (B[25], .3, 6)]
PULSE = [(B[i], 0.022) for i in range(25, 32)] + [(B[i] + P / 2, 0.012) for i in range(0, 24, 2)]
LEAK = [(B[0] + 0.05, 0.5, (255, 220, 120)), (B[12], 0.4, (120, 255, 140)), (B[24] + 0.1, 0.6, (255, 200, 110))]
SHAKE = [(B[7], 14, 0.4), (B[8], 10, 0.3)]
GRADE = dict(
    pre=dict(sat=0.55, con=1.12, lift=(0, .02, .05), gain=(.86, .92, 1.0), bright=0.84),
    main=dict(sat=1.14, con=1.12, lift=(0, .01, .015), gain=(1.03, 1.0, .96), bright=1.03),
    vig=0.3)
FADEIN = 0.3
FADEOUT = 0.4
SFX = [('whoosh', DROP - 0.47, 0.8), ('impact', DROP - 0.02, 0.85), ('boom', DROP - 0.01, 0.7),
       ('riser', DROP - 1.25, 0.3), ('boom', B[7] - 0.01, 0.5), ('glitch', B[19], 0.3),
       ('whoosh', B[24] - 0.48, 0.4), ('impact', B[25] - 0.02, 0.5)]
MFADEIN = 0.2
MFADEOUT = 0.4
