# 05 - F1 (racing)  |  music: MoonDeity - NEON BLADE (SoundCloud, official), drop 96.11s, ~96 bpm
# source: F1 (2025) exclusive final trailer 4K (Dailymotion x9sid18)
W_ = '/home/user/BSN/work/05_f1/'
SOURCES = {'a': dict(path=W_ + 'src/final.mp4'), 'b': dict(path=W_ + 'src/tr2.mp4')}
OUT = W_ + 'video_only.mp4'
MUSIC = W_ + 'music/neon_blade.wav'
DROP = 6.46
MSTART = 96.11 - DROP
P = 0.6231
B = [round(DROP + i * P, 3) for i in range(25)]
TEND = B[24]
A = 'auto'
CAR = (2,)
SHOTS = [
    dict(t0=0.0, t1=2.0, src='a', ss=15.66, sp=0.34, cx=.5, z=[(0, 1.0), (1, 1.08)], inn='none', pre=True),
    dict(t0=2.0, t1=3.5, src='a', ss=16.4, sp=0.8, cx=.5, z=[(0, 1.0), (1, 1.06)], inn='soft', pre=True),
    dict(t0=3.5, t1=5.0, src='a', ss=18.2, sp=0.44, cx=.5, z=[(0, 1.0), (1, 1.1)], inn='soft', pre=True),
    dict(t0=5.0, t1=DROP, src='a', ss=27.7, sp=0.65, cx=.5, z=[(0, 1.0), (1, 1.25)], inn='cut', pre=True),
    dict(t0=B[0], t1=B[2], src='a', ss=29.8, cx=A, cls=CAR, inn='hit'),
    dict(t0=B[2], t1=B[3], src='a', ss=47.85, cx=A, cls=CAR, mode='auto', inn='cut'),
    dict(t0=B[3], t1=B[4], src='a', ss=89.06, sp=0.9, cx=A, cls=CAR, mode='auto', inn='whip', dir=1),
    dict(t0=B[4], t1=B[5], src='a', ss=98.3, sp=0.9, cx=A, cls=CAR, mode='auto', inn='cut'),
    dict(t0=B[5], t1=B[6], src='a', ss=81.8, sp=0.85, cx=A, cls=CAR, mode='auto', inn='glitch'),
    dict(t0=B[6], t1=B[7], src='a', ss=55.62, cx=A, mode='auto', inn='cut'),
    dict(t0=B[7], t1=B[8], src='a', ss=96.4, cx=A, cls=CAR, mode='auto', inn='cut'),
    dict(t0=B[8], t1=B[9], src='a', ss=97.7, sp=0.9, cx=A, cls=CAR, mode='auto', inn='whip', dir=-1),
    dict(t0=B[9], t1=B[10], src='a', ss=22.1, cx=.5, inn='cut'),
    dict(t0=B[10], t1=B[12], src='a', ss=105.5, cx=A, cls=CAR, mode='auto', inn='zoomin'),
    dict(t0=B[12], t1=B[13], src='a', ss=113.4, cx=A, cls=CAR, inn='cut'),
    dict(t0=B[13], t1=B[14], src='a', ss=112.2, cx=A, cls=CAR, inn='cut'),
    dict(t0=B[14], t1=B[15], src='a', ss=117.55, cx=A, inn='glitch'),
    dict(t0=B[15], t1=B[16], src='a', ss=109.1, cx=A, cls=CAR, mode='auto', inn='cut'),
    dict(t0=B[16], t1=B[17], src='a', ss=76.6, cx=.5, mode='fit', fitw=0.45, inn='cut'),
    dict(t0=B[17], t1=B[18], src='a', ss=68.85, sp=0.8, cx=A, cls=CAR, mode='auto', inn='whip', dir=1),
    dict(t0=B[18], t1=B[19], src='a', ss=115.55, cx=.5, inn='cut'),
    dict(t0=B[19], t1=B[20], src='a', ss=111.5, cx=A, cls=CAR, mode='auto', inn='cut'),
    dict(t0=B[20], t1=TEND, src='a', ss=64.72, sp=[(0, 0.9), (.12, 0.55), (1, 0.55)], cx=A, z=[(0, 1.0), (1, 1.06)], inn='hit'),
]
CAPS = [
    dict(t0=0.35, t1=DROP, lines=['Amikor 7:52-kor ébredsz,', 'és 8-kor kezdődik', 'az óra:'], sizes=[70, 70, 70], y=1340),
    dict(t0=DROP, t1=B[20], lines=['Én a suliba menet:'], sizes=[96], y=330, pop=0.22),
    dict(t0=B[21], t1=TEND, lines=['7:59. Beértem.'], sizes=[110], y=1480, pop=0.3),
]
FLASH = [(5.0, 0.3, 5), (B[10], .25, 5), (B[21], .35, 6)]
PULSE = [(B[i], 0.025) for i in range(21, 24)]
LEAK = [(B[0] + 0.05, 0.5, (255, 140, 50)), (B[10], 0.4, (255, 90, 40)), (B[20] + 0.1, 0.6, (255, 170, 90))]
SHAKE = [(B[0], 16, 0.4), (B[5], 12, 0.3)]
GRADE = dict(
    pre=dict(sat=0.55, con=1.14, lift=(0, .02, .04), gain=(.88, .94, 1.0), bright=0.86),
    main=dict(sat=1.12, con=1.16, lift=(0, .015, .02), gain=(1.04, 1.0, .95), bright=1.02),
    vig=0.34)
FADEIN = 0.3
FADEOUT = 0.4
SFX = [('whoosh', DROP - 0.47, 0.85), ('impact', DROP - 0.02, 0.9), ('boom', DROP - 0.01, 0.75),
       ('riser', DROP - 1.25, 0.3), ('glitch', B[5], 0.3), ('glitch', B[14], 0.3),
       ('whoosh', B[20] - 0.48, 0.4), ('impact', B[21] - 0.02, 0.5)]
MFADEIN = 0.15
MFADEOUT = 0.45
