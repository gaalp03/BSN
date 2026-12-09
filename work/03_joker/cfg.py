# 03 - Joker (stairs dance)  |  music: CURSEDEVIL, DJ FKU & Skorde - TUCA DONKA (SoundCloud, Tribal Trap official)
# drop after the breakdown at 44.16s, ~130 bpm.  sources: Joker (2019) stairs-dance clip + final trailer (Dailymotion)
W_ = '/home/user/BSN/work/03_joker/'
SOURCES = {
    'st': dict(path=W_ + 'src/stairs_a.mp4', crop=(1848, 1040, 0, 0)),
    'tr': dict(path=W_ + 'src/trailer.mp4'),
}
OUT = W_ + 'video_only.mp4'
MUSIC = W_ + 'music/tuca_donka.wav'
DROP = 6.46
MSTART = 44.16 - DROP
P = 0.4615
B = [round(DROP + i * P, 3) for i in range(31)]
TEND = B[30]
A = 'auto'
SHOTS = [
    dict(t0=0.0, t1=2.3, src='st', ss=14.0, sp=0.8, cx=A, z=[(0, 1.0), (1, 1.08)], inn='none', pre=True),
    dict(t0=2.3, t1=4.15, src='st', ss=21.0, sp=0.8, cx=.5, z=[(0, 1.0), (1, 1.1)], inn='soft', pre=True),
    dict(t0=4.15, t1=5.5, src='tr', ss=75.1, sp=0.8, cx=A, inn='soft', pre=True),
    dict(t0=5.5, t1=DROP, src='st', ss=67.6, sp=0.7, cx=A, z=[(0, 1.05), (1, 1.25)], inn='cut', pre=True),
    dict(t0=B[0], t1=B[2], src='st', ss=25.6, cx=A, mode='auto', inn='hit'),
    dict(t0=B[2], t1=B[4], src='st', ss=36.0, cx=A, mode='auto', inn='cut'),
    dict(t0=B[4], t1=B[5], src='tr', ss=85.0, cx=A, inn='glitch'),
    dict(t0=B[5], t1=B[6], src='st', ss=42.0, cx=A, mode='fit', fitw=0.45, inn='cut'),
    dict(t0=B[6], t1=B[8], src='st', ss=51.0, cx=A, mode='auto', inn='whip', dir=1),
    dict(t0=B[8], t1=B[9], src='tr', ss=129.7, cx=A, inn='cut'),
    dict(t0=B[9], t1=B[10], src='st', ss=55.5, cx=A, mode='auto', inn='cut'),
    dict(t0=B[10], t1=B[12], src='st', ss=58.3, cx=A, mode='auto', inn='zoomin'),
    dict(t0=B[12], t1=B[13], src='tr', ss=121.0, cx=A, inn='cut'),
    dict(t0=B[13], t1=B[14], src='st', ss=61.3, cx=A, mode='auto', inn='cut'),
    dict(t0=B[14], t1=B[16], src='st', ss=59.0, cx=A, mode='auto', inn='cut'),
    dict(t0=B[16], t1=B[17], src='tr', ss=110.4, cx=A, inn='glitch'),
    dict(t0=B[17], t1=B[18], src='st', ss=46.5, cx=A, mode='auto', inn='cut'),
    dict(t0=B[18], t1=B[20], src='st', ss=258.0, cx=A, inn='whip', dir=-1),
    dict(t0=B[20], t1=B[21], src='st', ss=29.5, cx=A, mode='auto', inn='cut'),
    dict(t0=B[21], t1=B[22], src='st', ss=39.0, cx=A, mode='fit', fitw=0.5, inn='cut'),
    dict(t0=B[22], t1=B[24], src='st', ss=33.8, cx=A, mode='fit', fitw=0.5, inn='cut'),
    dict(t0=B[24], t1=TEND, src='st', ss=62.0, sp=[(0, 0.9), (.12, 0.45), (1, 0.45)], cx=A, mode='auto', inn='hit'),
]
CAPS = [
    dict(t0=0.35, t1=DROP, lines=['Amikor pénteken', 'kicsengetnek az', 'utolsó óráról:'], sizes=[76, 76, 76], y=1340),
    dict(t0=DROP, t1=TEND, lines=['Én:'], sizes=[150], y=320, pop=0.25),
]
FLASH = [(5.5, 0.3, 5), (B[12], .25, 5), (B[18], .25, 5)]
PULSE = [(B[i], 0.025) for i in range(25, 30)] + [(B[i] + P / 2, 0.012) for i in range(0, 24, 2)]
LEAK = [(B[0] + 0.05, 0.5, (255, 170, 60)), (B[8], 0.4, (255, 120, 40)), (B[24] + 0.1, 0.6, (255, 160, 70))]
SHAKE = [(B[14], 10, 0.3)]
GRADE = dict(
    pre=dict(sat=0.6, con=1.12, lift=(0, .03, .03), gain=(.9, .97, .95), bright=0.86),
    main=dict(sat=1.08, con=1.14, lift=(0, .02, .02), gain=(1.05, 1.0, .93), bright=1.02),
    vig=0.34)
FADEIN = 0.3
FADEOUT = 0.35
SFX = [('whoosh', DROP - 0.47, 0.8), ('impact', DROP - 0.02, 0.9), ('boom', DROP - 0.01, 0.7),
       ('riser', DROP - 1.25, 0.3), ('glitch', B[4], 0.3), ('glitch', B[16], 0.3),
       ('whoosh', B[24] - 0.48, 0.4), ('impact', B[24] - 0.02, 0.5)]
MFADEIN = 0.15
MFADEOUT = 0.35
