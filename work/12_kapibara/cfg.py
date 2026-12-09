# 12 - Capybara (random edit, no meme text): chill capybaras on a hard phonk
# music: ZWE1HVNDXR - LOVELY BASTARDS w/ yatashigang (SoundCloud, official), drop 25.69s, 147.6 bpm
# sources (Dailymotion): capybaras in yuzu hot tub (x2hdwfb), Japanese zoo yuzu spa (x6zqs82), Choco capybara yawn (x6zfc5c),
#   swimming capybara (x4uxdhf, x4v99z1), cat among capybaras (x8gz5pe), capybara + collies (x4fhl13), tooth chattering (x6z7yo4), pond (x9lz4hc)
W_ = '/home/user/BSN/work/12_kapibara/'
SOURCES = {k: dict(path=W_ + f'src/{k}.mp4') for k in
           ['hottub', 'spa', 'yawn', 'swim1', 'swim2', 'cat', 'collies', 'chatter', 'pond', 'massage']}
OUT = W_ + 'video_only.mp4'
MUSIC = W_ + 'music/lovely_bastards.wav'
DROP = 6.5
MSTART = 25.691 - DROP
P = 0.4066
B = [round(DROP + i * P, 3) for i in range(37)]
TEND = B[36]
A = 'auto'
AN = (14, 15, 16, 17, 18, 19, 20, 21, 22, 23)
SHOTS = [
    # chill intro
    dict(t0=0.0, t1=2.2, src='hottub', ss=12.0, sp=0.8, cx=.5, z=[(0, 1.0), (1, 1.08)], inn='none', pre=True),
    dict(t0=2.2, t1=4.0, src='spa', ss=42.0, sp=0.8, cx=.34, z=[(0, 1.0), (1, 1.06)], inn='soft', pre=True),
    dict(t0=4.0, t1=5.3, src='yawn', ss=0.4, sp=0.8, cx=.72, z=[(0, 1.0), (1, 1.06)], inn='soft', pre=True),
    dict(t0=5.3, t1=DROP, src='yawn', ss=4.6, sp=0.75, cx=[(0, .74), (1, .66)], z=[(0, 1.0), (1, 1.2)], inn='cut', pre=True),
    # DROP
    dict(t0=B[0], t1=B[2], src='swim1', ss=6.0, cx=A, cls=AN, inn='hit'),
    dict(t0=B[2], t1=B[3], src='cat', ss=17.4, cx=.56, inn='cut'),
    dict(t0=B[3], t1=B[4], src='swim1', ss=24.0, cx=A, cls=AN, inn='cut'),
    dict(t0=B[4], t1=B[6], src='swim1', ss=109.3, cx=[(0, .52), (1, .6)], inn='whip', dir=1),
    dict(t0=B[6], t1=B[7], src='hottub', ss=20.0, cx=.5, inn='cut'),
    dict(t0=B[7], t1=B[8], src='spa', ss=43.0, cx=.5, inn='glitch'),
    dict(t0=B[8], t1=B[10], src='yawn', ss=1.6, cx=.74, inn='zoomin'),
    dict(t0=B[10], t1=B[11], src='yawn', ss=15.0, cx=.5, inn='cut'),
    dict(t0=B[11], t1=B[12], src='swim2', ss=40.0, cx=A, cls=AN, inn='cut'),
    dict(t0=B[12], t1=B[14], src='collies', ss=20.0, cx=A, cls=AN, inn='cut'),
    dict(t0=B[14], t1=B[15], src='cat', ss=20.2, cx=.45, inn='cut'),
    dict(t0=B[15], t1=B[16], src='massage', ss=0.3, cx=.22, inn='cut'),
    dict(t0=B[16], t1=B[18], src='swim1', ss=66.0, cx=A, cls=AN, inn='whip', dir=-1),
    dict(t0=B[18], t1=B[19], src='hottub', ss=49.0, cx=.45, inn='cut'),
    dict(t0=B[19], t1=B[20], src='yawn', ss=7.3, cx=.6, inn='glitch'),
    dict(t0=B[20], t1=B[22], src='hottub', ss=30.0, cx=.5, inn='zoomin'),
    dict(t0=B[22], t1=B[23], src='swim2', ss=78.0, cx=A, cls=AN, inn='cut'),
    dict(t0=B[23], t1=B[24], src='collies', ss=82.0, cx=.64, inn='cut'),
    dict(t0=B[24], t1=B[26], src='cat', ss=30.5, cx=.5, mode='fit', fitw=0.5, inn='cut'),
    dict(t0=B[26], t1=B[27], src='swim1', ss=112.0, cx=.62, inn='cut'),
    dict(t0=B[27], t1=B[28], src='pond', ss=6.0, cx=A, cls=AN, inn='cut'),
    dict(t0=B[28], t1=B[30], src='spa', ss=60.4, cx=.5, inn='zoomin'),
    # deadpan finale: capybara chilling in the yuzu bath, slow-mo
    dict(t0=B[30], t1=TEND, src='spa', ss=22.2, sp=[(0, 0.9), (.1, 0.5), (1, 0.5)], cx=.73, z=[(0, 1.0), (1, 1.14)], inn='hit'),
]
CAPS = []
FLASH = [(4.0, 0.2, 4), (5.3, 0.3, 5), (B[8], .3, 5), (B[20], .3, 5)]
PULSE = [(B[i], 0.03) for i in range(31, 36)] + [(B[i] + P, 0.015) for i in range(0, 30, 2)]
LEAK = [(B[0] + 0.05, 0.5, (255, 210, 120)), (B[16], 0.4, (120, 220, 255)), (B[30] + 0.1, 0.6, (255, 200, 90))]
SHAKE = [(B[0], 16, 0.4), (B[8], 12, 0.3), (B[20], 12, 0.3)]
GRADE = dict(
    pre=dict(sat=0.62, con=1.1, lift=(0, .02, .035), gain=(.92, .95, 1.0), bright=0.88),
    main=dict(sat=1.15, con=1.12, lift=(0, .01, .01), gain=(1.04, 1.0, .95), bright=1.03),
    vig=0.3)
FADEIN = 0.3
FADEOUT = 0.35
SFX = [('whoosh', DROP - 0.47, 0.8), ('impact', DROP - 0.02, 0.85), ('boom', DROP - 0.01, 0.7),
       ('riser', DROP - 1.25, 0.3), ('glitch', B[7], 0.3), ('glitch', B[19], 0.3),
       ('whoosh', B[30] - 0.48, 0.4), ('tape', B[30] - 0.02, 0.4)]
MFADEIN = 0.2
MFADEOUT = 0.35
