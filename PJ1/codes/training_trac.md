## MultiStepLR, pureCNN
```
PS C:\Users\吴羽茜\Desktop\Project1-2026\PJ1\codes> python test_train.py
epoch: 0, iter: 0/3125, total_iter: 1
  [Train] loss: 2.2991, score: 0.2500
epoch: 0, iter: 100/3125, total_iter: 101
  [Train] loss: 2.2975, score: 0.1875
epoch: 0, iter: 200/3125, total_iter: 201
  [Train] loss: 2.2756, score: 0.3750
epoch: 0, iter: 300/3125, total_iter: 301
  [Train] loss: 2.2538, score: 0.3750
epoch: 0, iter: 400/3125, total_iter: 401
  [Train] loss: 2.1888, score: 0.2500

[Evaluation at iteration 500]
  [Dev] loss: 2.0632, score: 0.4050
  🎉 Best accuracy updated: 0.00000 --> 0.40500
epoch: 0, iter: 500/3125, total_iter: 501
  [Train] loss: 2.0652, score: 0.5000
epoch: 0, iter: 600/3125, total_iter: 601
  [Train] loss: 1.7752, score: 0.6250
epoch: 0, iter: 700/3125, total_iter: 701
  [Train] loss: 1.4156, score: 0.8125
epoch: 0, iter: 800/3125, total_iter: 801
  [Train] loss: 0.9313, score: 0.6875
epoch: 0, iter: 900/3125, total_iter: 901
  [Train] loss: 0.6257, score: 0.8125

[Evaluation at iteration 1000]
  [Dev] loss: 0.6361, score: 0.8378
  🎉 Best accuracy updated: 0.40500 --> 0.83780
epoch: 0, iter: 1000/3125, total_iter: 1001
  [Train] loss: 0.9130, score: 0.6875
epoch: 0, iter: 1100/3125, total_iter: 1101
  [Train] loss: 0.5235, score: 0.8750
epoch: 0, iter: 1200/3125, total_iter: 1201
  [Train] loss: 0.4783, score: 0.8750
epoch: 0, iter: 1300/3125, total_iter: 1301
  [Train] loss: 0.7021, score: 0.7500
epoch: 0, iter: 1400/3125, total_iter: 1401
  [Train] loss: 0.4472, score: 0.8125

[Evaluation at iteration 1500]
  [Dev] loss: 0.4480, score: 0.8733
  🎉 Best accuracy updated: 0.83780 --> 0.87330
epoch: 0, iter: 1500/3125, total_iter: 1501
  [Train] loss: 0.7326, score: 0.8125
epoch: 0, iter: 1600/3125, total_iter: 1601
  [Train] loss: 0.2648, score: 1.0000
epoch: 0, iter: 1700/3125, total_iter: 1701
  [Train] loss: 0.8068, score: 0.7500
epoch: 0, iter: 1800/3125, total_iter: 1801
  [Train] loss: 0.4164, score: 0.9375
epoch: 0, iter: 1900/3125, total_iter: 1901
  [Train] loss: 0.4016, score: 0.9375

[Evaluation at iteration 2000]
  [Dev] loss: 0.3947, score: 0.8903
  🎉 Best accuracy updated: 0.87330 --> 0.89030
epoch: 0, iter: 2000/3125, total_iter: 2001
  [Train] loss: 0.4076, score: 0.8125
epoch: 0, iter: 2100/3125, total_iter: 2101
  [Train] loss: 0.3999, score: 0.8125
epoch: 0, iter: 2200/3125, total_iter: 2201
  [Train] loss: 0.1135, score: 0.9375
epoch: 0, iter: 2300/3125, total_iter: 2301
  [Train] loss: 0.2504, score: 0.9375
epoch: 0, iter: 2400/3125, total_iter: 2401
  [Train] loss: 0.2065, score: 0.9375

[Evaluation at iteration 2500]
  [Dev] loss: 0.3745, score: 0.8918
  🎉 Best accuracy updated: 0.89030 --> 0.89180
epoch: 0, iter: 2500/3125, total_iter: 2501
  [Train] loss: 0.9056, score: 0.8125
epoch: 0, iter: 2600/3125, total_iter: 2601
  [Train] loss: 0.1300, score: 1.0000
epoch: 0, iter: 2700/3125, total_iter: 2701
  [Train] loss: 0.1218, score: 1.0000
epoch: 0, iter: 2800/3125, total_iter: 2801
  [Train] loss: 0.2846, score: 0.9375
epoch: 0, iter: 2900/3125, total_iter: 2901
  [Train] loss: 0.1348, score: 1.0000

[Evaluation at iteration 3000]
  [Dev] loss: 0.3626, score: 0.8967
  🎉 Best accuracy updated: 0.89180 --> 0.89670
epoch: 0, iter: 3000/3125, total_iter: 3001
  [Train] loss: 0.1594, score: 1.0000
epoch: 0, iter: 3100/3125, total_iter: 3101
  [Train] loss: 0.1919, score: 0.8750
epoch: 1, iter: 0/3125, total_iter: 3126
  [Train] loss: 0.1716, score: 0.9375
epoch: 1, iter: 100/3125, total_iter: 3226
  [Train] loss: 0.3053, score: 0.8750
epoch: 1, iter: 200/3125, total_iter: 3326
  [Train] loss: 0.1199, score: 1.0000
epoch: 1, iter: 300/3125, total_iter: 3426
  [Train] loss: 0.2456, score: 0.8750

[Evaluation at iteration 3500]
  [Dev] loss: 0.3526, score: 0.9004
  🎉 Best accuracy updated: 0.89670 --> 0.90040
epoch: 1, iter: 400/3125, total_iter: 3526
  [Train] loss: 0.8027, score: 0.7500
epoch: 1, iter: 500/3125, total_iter: 3626
  [Train] loss: 0.2366, score: 0.9375
epoch: 1, iter: 600/3125, total_iter: 3726
  [Train] loss: 0.0929, score: 1.0000
epoch: 1, iter: 700/3125, total_iter: 3826
  [Train] loss: 0.1024, score: 1.0000
epoch: 1, iter: 800/3125, total_iter: 3926
  [Train] loss: 0.3558, score: 0.8750

[Evaluation at iteration 4000]
  [Dev] loss: 0.3366, score: 0.9024
  🎉 Best accuracy updated: 0.90040 --> 0.90240
epoch: 1, iter: 900/3125, total_iter: 4026
  [Train] loss: 0.1479, score: 0.9375
epoch: 1, iter: 1000/3125, total_iter: 4126
  [Train] loss: 0.2173, score: 0.9375
epoch: 1, iter: 1100/3125, total_iter: 4226
  [Train] loss: 0.0624, score: 1.0000
epoch: 1, iter: 1200/3125, total_iter: 4326
  [Train] loss: 0.0604, score: 1.0000
epoch: 1, iter: 1300/3125, total_iter: 4426
  [Train] loss: 0.4237, score: 0.9375

[Evaluation at iteration 4500]
  [Dev] loss: 0.3334, score: 0.9040
  🎉 Best accuracy updated: 0.90240 --> 0.90400
epoch: 1, iter: 1400/3125, total_iter: 4526
  [Train] loss: 0.2625, score: 0.9375
epoch: 1, iter: 1500/3125, total_iter: 4626
  [Train] loss: 0.5763, score: 0.7500
epoch: 1, iter: 1600/3125, total_iter: 4726
  [Train] loss: 0.4189, score: 0.8125
epoch: 1, iter: 1700/3125, total_iter: 4826
  [Train] loss: 0.0862, score: 1.0000
epoch: 1, iter: 1800/3125, total_iter: 4926
  [Train] loss: 0.2709, score: 0.8750

[Evaluation at iteration 5000]
  [Dev] loss: 0.3219, score: 0.9072
  🎉 Best accuracy updated: 0.90400 --> 0.90720
epoch: 1, iter: 1900/3125, total_iter: 5026
  [Train] loss: 0.4072, score: 0.8750
epoch: 1, iter: 2000/3125, total_iter: 5126
  [Train] loss: 0.2583, score: 0.9375
epoch: 1, iter: 2100/3125, total_iter: 5226
  [Train] loss: 0.2454, score: 0.8750
epoch: 1, iter: 2200/3125, total_iter: 5326
  [Train] loss: 0.2521, score: 0.8750
epoch: 1, iter: 2300/3125, total_iter: 5426
  [Train] loss: 0.4078, score: 0.9375

[Evaluation at iteration 5500]
  [Dev] loss: 0.3172, score: 0.9116
  🎉 Best accuracy updated: 0.90720 --> 0.91160
epoch: 1, iter: 2400/3125, total_iter: 5526
  [Train] loss: 0.7559, score: 0.8750
epoch: 1, iter: 2500/3125, total_iter: 5626
  [Train] loss: 0.1607, score: 0.9375
epoch: 1, iter: 2600/3125, total_iter: 5726
  [Train] loss: 0.0647, score: 1.0000
epoch: 1, iter: 2700/3125, total_iter: 5826
  [Train] loss: 0.1595, score: 1.0000
epoch: 1, iter: 2800/3125, total_iter: 5926
  [Train] loss: 0.0366, score: 1.0000

[Evaluation at iteration 6000]
  [Dev] loss: 0.3131, score: 0.9104
epoch: 1, iter: 2900/3125, total_iter: 6026
  [Train] loss: 0.3881, score: 0.8750
epoch: 1, iter: 3000/3125, total_iter: 6126
  [Train] loss: 0.2721, score: 0.8750
epoch: 1, iter: 3100/3125, total_iter: 6226
  [Train] loss: 0.2241, score: 0.9375
epoch: 2, iter: 0/3125, total_iter: 6251
  [Train] loss: 0.6566, score: 0.8750
epoch: 2, iter: 100/3125, total_iter: 6351
  [Train] loss: 0.3062, score: 0.9375
epoch: 2, iter: 200/3125, total_iter: 6451
  [Train] loss: 0.1402, score: 0.9375

[Evaluation at iteration 6500]
  [Dev] loss: 0.3081, score: 0.9147
  🎉 Best accuracy updated: 0.91160 --> 0.91470
epoch: 2, iter: 300/3125, total_iter: 6551
  [Train] loss: 0.0837, score: 1.0000
epoch: 2, iter: 400/3125, total_iter: 6651
  [Train] loss: 0.2738, score: 0.8750
epoch: 2, iter: 500/3125, total_iter: 6751
  [Train] loss: 0.4853, score: 0.8125
epoch: 2, iter: 600/3125, total_iter: 6851
  [Train] loss: 0.4365, score: 0.8125
epoch: 2, iter: 700/3125, total_iter: 6951
  [Train] loss: 0.4308, score: 0.8125

[Evaluation at iteration 7000]
  [Dev] loss: 0.3088, score: 0.9103
epoch: 2, iter: 800/3125, total_iter: 7051
  [Train] loss: 0.1474, score: 0.9375
epoch: 2, iter: 900/3125, total_iter: 7151
  [Train] loss: 0.4299, score: 0.8750
epoch: 2, iter: 1000/3125, total_iter: 7251
  [Train] loss: 0.4246, score: 0.9375
epoch: 2, iter: 1100/3125, total_iter: 7351
  [Train] loss: 0.7990, score: 0.9375
epoch: 2, iter: 1200/3125, total_iter: 7451
  [Train] loss: 0.6326, score: 0.8750

[Evaluation at iteration 7500]
  [Dev] loss: 0.3003, score: 0.9130
epoch: 2, iter: 1300/3125, total_iter: 7551
  [Train] loss: 0.1636, score: 0.9375
epoch: 2, iter: 1400/3125, total_iter: 7651
  [Train] loss: 0.0416, score: 1.0000
epoch: 2, iter: 1500/3125, total_iter: 7751
  [Train] loss: 0.1374, score: 0.9375
epoch: 2, iter: 1600/3125, total_iter: 7851
  [Train] loss: 0.2638, score: 0.8750
epoch: 2, iter: 1700/3125, total_iter: 7951
  [Train] loss: 1.3579, score: 0.7500

[Evaluation at iteration 8000]
  [Dev] loss: 0.2968, score: 0.9175
  🎉 Best accuracy updated: 0.91470 --> 0.91750
epoch: 2, iter: 1800/3125, total_iter: 8051
  [Train] loss: 0.2593, score: 0.8750
epoch: 2, iter: 1900/3125, total_iter: 8151
  [Train] loss: 0.1133, score: 1.0000
epoch: 2, iter: 2000/3125, total_iter: 8251
  [Train] loss: 0.2240, score: 0.9375
epoch: 2, iter: 2100/3125, total_iter: 8351
  [Train] loss: 0.1817, score: 1.0000
epoch: 2, iter: 2200/3125, total_iter: 8451
  [Train] loss: 0.2181, score: 0.9375

[Evaluation at iteration 8500]
  [Dev] loss: 0.2959, score: 0.9155
epoch: 2, iter: 2300/3125, total_iter: 8551
  [Train] loss: 0.4617, score: 0.8125
epoch: 2, iter: 2400/3125, total_iter: 8651
  [Train] loss: 0.2574, score: 0.8750
epoch: 2, iter: 2500/3125, total_iter: 8751
  [Train] loss: 0.0668, score: 1.0000
epoch: 2, iter: 2600/3125, total_iter: 8851
  [Train] loss: 0.1204, score: 0.9375
epoch: 2, iter: 2700/3125, total_iter: 8951
  [Train] loss: 0.3059, score: 0.8750

[Evaluation at iteration 9000]
  [Dev] loss: 0.2934, score: 0.9157
epoch: 2, iter: 2800/3125, total_iter: 9051
  [Train] loss: 0.2361, score: 0.9375
epoch: 2, iter: 2900/3125, total_iter: 9151
  [Train] loss: 0.2490, score: 0.9375
epoch: 2, iter: 3000/3125, total_iter: 9251
  [Train] loss: 0.6669, score: 0.8125
epoch: 2, iter: 3100/3125, total_iter: 9351
  [Train] loss: 0.5583, score: 0.9375
epoch: 3, iter: 0/3125, total_iter: 9376
  [Train] loss: 0.0891, score: 1.0000
epoch: 3, iter: 100/3125, total_iter: 9476
  [Train] loss: 0.0711, score: 1.0000

[Evaluation at iteration 9500]
  [Dev] loss: 0.2924, score: 0.9180
  🎉 Best accuracy updated: 0.91750 --> 0.91800
epoch: 3, iter: 200/3125, total_iter: 9576
  [Train] loss: 0.2641, score: 0.8750
epoch: 3, iter: 300/3125, total_iter: 9676
  [Train] loss: 0.2717, score: 0.8125
epoch: 3, iter: 400/3125, total_iter: 9776
  [Train] loss: 0.1165, score: 1.0000
epoch: 3, iter: 500/3125, total_iter: 9876
  [Train] loss: 0.0523, score: 1.0000
epoch: 3, iter: 600/3125, total_iter: 9976
  [Train] loss: 0.2578, score: 0.9375

[Evaluation at iteration 10000]
  [Dev] loss: 0.2897, score: 0.9181
  🎉 Best accuracy updated: 0.91800 --> 0.91810
epoch: 3, iter: 700/3125, total_iter: 10076
  [Train] loss: 0.4045, score: 0.8750
epoch: 3, iter: 800/3125, total_iter: 10176
  [Train] loss: 0.1300, score: 1.0000
epoch: 3, iter: 900/3125, total_iter: 10276
  [Train] loss: 0.3315, score: 0.8750
epoch: 3, iter: 1000/3125, total_iter: 10376
  [Train] loss: 0.3434, score: 0.9375
epoch: 3, iter: 1100/3125, total_iter: 10476
  [Train] loss: 0.2535, score: 0.8750

[Evaluation at iteration 10500]
  [Dev] loss: 0.2878, score: 0.9188
  🎉 Best accuracy updated: 0.91810 --> 0.91880
epoch: 3, iter: 1200/3125, total_iter: 10576
  [Train] loss: 0.2025, score: 0.9375
epoch: 3, iter: 1300/3125, total_iter: 10676
  [Train] loss: 0.5781, score: 0.9375
epoch: 3, iter: 1400/3125, total_iter: 10776
  [Train] loss: 0.0510, score: 1.0000
epoch: 3, iter: 1500/3125, total_iter: 10876
  [Train] loss: 0.3181, score: 0.9375
epoch: 3, iter: 1600/3125, total_iter: 10976
  [Train] loss: 0.2158, score: 0.9375

[Evaluation at iteration 11000]
  [Dev] loss: 0.2866, score: 0.9183
epoch: 3, iter: 1700/3125, total_iter: 11076
  [Train] loss: 0.0540, score: 1.0000
epoch: 3, iter: 1800/3125, total_iter: 11176
  [Train] loss: 0.4020, score: 0.8750
epoch: 3, iter: 1900/3125, total_iter: 11276
  [Train] loss: 0.3429, score: 0.9375
epoch: 3, iter: 2000/3125, total_iter: 11376
  [Train] loss: 0.4624, score: 0.8750
epoch: 3, iter: 2100/3125, total_iter: 11476
  [Train] loss: 0.3118, score: 0.8750

[Evaluation at iteration 11500]
  [Dev] loss: 0.2854, score: 0.9191
  🎉 Best accuracy updated: 0.91880 --> 0.91910
epoch: 3, iter: 2200/3125, total_iter: 11576
  [Train] loss: 0.5952, score: 0.8125
epoch: 3, iter: 2300/3125, total_iter: 11676
  [Train] loss: 0.0507, score: 1.0000
epoch: 3, iter: 2400/3125, total_iter: 11776
  [Train] loss: 0.5440, score: 0.8750
epoch: 3, iter: 2500/3125, total_iter: 11876
  [Train] loss: 0.2707, score: 0.9375
epoch: 3, iter: 2600/3125, total_iter: 11976
  [Train] loss: 0.3060, score: 0.8750

[Evaluation at iteration 12000]
  [Dev] loss: 0.2838, score: 0.9200
  🎉 Best accuracy updated: 0.91910 --> 0.92000
epoch: 3, iter: 2700/3125, total_iter: 12076
  [Train] loss: 0.2340, score: 0.9375
epoch: 3, iter: 2800/3125, total_iter: 12176
  [Train] loss: 0.4015, score: 0.8125
epoch: 3, iter: 2900/3125, total_iter: 12276
  [Train] loss: 0.2608, score: 0.9375
epoch: 3, iter: 3000/3125, total_iter: 12376
  [Train] loss: 0.3304, score: 0.9375
epoch: 3, iter: 3100/3125, total_iter: 12476
  [Train] loss: 0.4008, score: 0.8125

[Evaluation at iteration 12500]
  [Dev] loss: 0.2831, score: 0.9201
  🎉 Best accuracy updated: 0.92000 --> 0.92010
epoch: 4, iter: 0/3125, total_iter: 12501
  [Train] loss: 0.2942, score: 0.9375
epoch: 4, iter: 100/3125, total_iter: 12601
  [Train] loss: 0.5226, score: 0.8750
epoch: 4, iter: 200/3125, total_iter: 12701
  [Train] loss: 0.3389, score: 0.9375
epoch: 4, iter: 300/3125, total_iter: 12801
  [Train] loss: 0.6436, score: 0.8125
epoch: 4, iter: 400/3125, total_iter: 12901
  [Train] loss: 0.3428, score: 0.9375

[Evaluation at iteration 13000]
  [Dev] loss: 0.2823, score: 0.9200
epoch: 4, iter: 500/3125, total_iter: 13001
  [Train] loss: 0.1176, score: 1.0000
epoch: 4, iter: 600/3125, total_iter: 13101
  [Train] loss: 0.3658, score: 0.8750
epoch: 4, iter: 700/3125, total_iter: 13201
  [Train] loss: 0.1689, score: 0.9375
epoch: 4, iter: 800/3125, total_iter: 13301
  [Train] loss: 0.1395, score: 1.0000
epoch: 4, iter: 900/3125, total_iter: 13401
  [Train] loss: 0.1094, score: 0.9375

[Evaluation at iteration 13500]
  [Dev] loss: 0.2815, score: 0.9209
  🎉 Best accuracy updated: 0.92010 --> 0.92090
epoch: 4, iter: 1000/3125, total_iter: 13501
  [Train] loss: 0.2724, score: 0.9375
epoch: 4, iter: 1100/3125, total_iter: 13601
  [Train] loss: 0.1386, score: 1.0000
epoch: 4, iter: 1200/3125, total_iter: 13701
  [Train] loss: 0.5263, score: 0.8750
epoch: 4, iter: 1300/3125, total_iter: 13801
  [Train] loss: 0.1373, score: 1.0000
epoch: 4, iter: 1400/3125, total_iter: 13901
  [Train] loss: 0.4723, score: 0.8125

[Evaluation at iteration 14000]
  [Dev] loss: 0.2800, score: 0.9209
epoch: 4, iter: 1500/3125, total_iter: 14001
  [Train] loss: 0.1058, score: 1.0000
epoch: 4, iter: 1600/3125, total_iter: 14101
  [Train] loss: 0.1761, score: 1.0000
epoch: 4, iter: 1700/3125, total_iter: 14201
  [Train] loss: 0.2294, score: 0.9375
epoch: 4, iter: 1800/3125, total_iter: 14301
  [Train] loss: 0.1091, score: 1.0000
epoch: 4, iter: 1900/3125, total_iter: 14401
  [Train] loss: 0.0381, score: 1.0000

[Evaluation at iteration 14500]
  [Dev] loss: 0.2793, score: 0.9226
  🎉 Best accuracy updated: 0.92090 --> 0.92260
epoch: 4, iter: 2000/3125, total_iter: 14501
  [Train] loss: 0.2270, score: 0.8750
epoch: 4, iter: 2100/3125, total_iter: 14601
  [Train] loss: 0.1314, score: 1.0000
epoch: 4, iter: 2200/3125, total_iter: 14701
  [Train] loss: 0.1367, score: 0.9375
epoch: 4, iter: 2300/3125, total_iter: 14801
  [Train] loss: 0.4110, score: 0.8750
epoch: 4, iter: 2400/3125, total_iter: 14901
  [Train] loss: 0.0901, score: 1.0000

[Evaluation at iteration 15000]
  [Dev] loss: 0.2789, score: 0.9215
epoch: 4, iter: 2500/3125, total_iter: 15001
  [Train] loss: 0.1268, score: 0.9375
epoch: 4, iter: 2600/3125, total_iter: 15101
  [Train] loss: 0.3116, score: 0.9375
epoch: 4, iter: 2700/3125, total_iter: 15201
  [Train] loss: 0.3864, score: 0.8125
epoch: 4, iter: 2800/3125, total_iter: 15301
  [Train] loss: 0.4480, score: 0.9375
epoch: 4, iter: 2900/3125, total_iter: 15401
  [Train] loss: 0.5437, score: 0.8125

[Evaluation at iteration 15500]
  [Dev] loss: 0.2784, score: 0.9220
epoch: 4, iter: 3000/3125, total_iter: 15501
  [Train] loss: 0.2865, score: 0.8750
epoch: 4, iter: 3100/3125, total_iter: 15601
  [Train] loss: 0.2399, score: 0.8750

==================================================
Training completed! Best validation accuracy: 0.9226
==================================================
```

## MultiStepLR, translateCNN
```
PS C:\Users\吴羽茜\Desktop\Project1-2026\PJ1\codes> python train_translate.py
Creating augmented dataset with translation...
Original training samples: 50000
Augmented training samples: 100000
epoch: 0, iter: 0/6250, total_iter: 1
  [Train] loss: 2.3024, score: 0.0000
epoch: 0, iter: 100/6250, total_iter: 101
  [Train] loss: 2.3028, score: 0.1250
epoch: 0, iter: 200/6250, total_iter: 201
  [Train] loss: 2.2949, score: 0.1250
epoch: 0, iter: 300/6250, total_iter: 301
  [Train] loss: 2.3034, score: 0.2500
epoch: 0, iter: 400/6250, total_iter: 401
  [Train] loss: 2.2772, score: 0.3750

[Evaluation at iteration 500]
  [Dev] loss: 2.2563, score: 0.4569
  🎉 Best accuracy updated: 0.00000 --> 0.45690
epoch: 0, iter: 500/6250, total_iter: 501
  [Train] loss: 2.2534, score: 0.4375
epoch: 0, iter: 600/6250, total_iter: 601
  [Train] loss: 2.2308, score: 0.6250
epoch: 0, iter: 700/6250, total_iter: 701
  [Train] loss: 2.1644, score: 0.5000
epoch: 0, iter: 800/6250, total_iter: 801
  [Train] loss: 2.0002, score: 0.5000
epoch: 0, iter: 900/6250, total_iter: 901
  [Train] loss: 1.8988, score: 0.5625

[Evaluation at iteration 1000]
  [Dev] loss: 1.4130, score: 0.6674
  🎉 Best accuracy updated: 0.45690 --> 0.66740
epoch: 0, iter: 1000/6250, total_iter: 1001
  [Train] loss: 1.4008, score: 0.6250
epoch: 0, iter: 1100/6250, total_iter: 1101
  [Train] loss: 1.1644, score: 0.7500
epoch: 0, iter: 1200/6250, total_iter: 1201
  [Train] loss: 1.4160, score: 0.6250
epoch: 0, iter: 1300/6250, total_iter: 1301
  [Train] loss: 0.9195, score: 0.8750
epoch: 0, iter: 1400/6250, total_iter: 1401
  [Train] loss: 0.7772, score: 0.7500

[Evaluation at iteration 1500]
  [Dev] loss: 0.6133, score: 0.8417
  🎉 Best accuracy updated: 0.66740 --> 0.84170
epoch: 0, iter: 1500/6250, total_iter: 1501
  [Train] loss: 0.5292, score: 0.8125
epoch: 0, iter: 1600/6250, total_iter: 1601
  [Train] loss: 0.5057, score: 0.8750
epoch: 0, iter: 1700/6250, total_iter: 1701
  [Train] loss: 0.5783, score: 0.8125
epoch: 0, iter: 1800/6250, total_iter: 1801
  [Train] loss: 1.5688, score: 0.5625
epoch: 0, iter: 1900/6250, total_iter: 1901
  [Train] loss: 0.8780, score: 0.6875

[Evaluation at iteration 2000]
  [Dev] loss: 0.4883, score: 0.8626
  🎉 Best accuracy updated: 0.84170 --> 0.86260
epoch: 0, iter: 2000/6250, total_iter: 2001
  [Train] loss: 0.6928, score: 0.8750
epoch: 0, iter: 2100/6250, total_iter: 2101
  [Train] loss: 0.3183, score: 0.9375
epoch: 0, iter: 2200/6250, total_iter: 2201
  [Train] loss: 0.6223, score: 0.7500
epoch: 0, iter: 2300/6250, total_iter: 2301
  [Train] loss: 1.1913, score: 0.6250
epoch: 0, iter: 2400/6250, total_iter: 2401
  [Train] loss: 0.6946, score: 0.8125

[Evaluation at iteration 2500]
  [Dev] loss: 0.4410, score: 0.8734
  🎉 Best accuracy updated: 0.86260 --> 0.87340
epoch: 0, iter: 2500/6250, total_iter: 2501
  [Train] loss: 0.5963, score: 0.8750
epoch: 0, iter: 2600/6250, total_iter: 2601
  [Train] loss: 0.4897, score: 0.8750
epoch: 0, iter: 2700/6250, total_iter: 2701
  [Train] loss: 0.4362, score: 0.9375
epoch: 0, iter: 2800/6250, total_iter: 2801
  [Train] loss: 0.6769, score: 0.7500
epoch: 0, iter: 2900/6250, total_iter: 2901
  [Train] loss: 0.5531, score: 0.7500

[Evaluation at iteration 3000]
  [Dev] loss: 0.3864, score: 0.8951
  🎉 Best accuracy updated: 0.87340 --> 0.89510
epoch: 0, iter: 3000/6250, total_iter: 3001
  [Train] loss: 0.3357, score: 0.9375
epoch: 0, iter: 3100/6250, total_iter: 3101
  [Train] loss: 0.5399, score: 0.8125
epoch: 0, iter: 3200/6250, total_iter: 3201
  [Train] loss: 0.3970, score: 0.8125
epoch: 0, iter: 3300/6250, total_iter: 3301
  [Train] loss: 0.4205, score: 0.8125
epoch: 0, iter: 3400/6250, total_iter: 3401
  [Train] loss: 0.5407, score: 0.8125

[Evaluation at iteration 3500]
  [Dev] loss: 0.3573, score: 0.9035
  🎉 Best accuracy updated: 0.89510 --> 0.90350
epoch: 0, iter: 3500/6250, total_iter: 3501
  [Train] loss: 0.3600, score: 0.9375
epoch: 0, iter: 3600/6250, total_iter: 3601
  [Train] loss: 0.2055, score: 1.0000
epoch: 0, iter: 3700/6250, total_iter: 3701
  [Train] loss: 1.0934, score: 0.7500
epoch: 0, iter: 3800/6250, total_iter: 3801
  [Train] loss: 0.4641, score: 0.8750
epoch: 0, iter: 3900/6250, total_iter: 3901
  [Train] loss: 0.7189, score: 0.6250

[Evaluation at iteration 4000]
  [Dev] loss: 0.3378, score: 0.9072
  🎉 Best accuracy updated: 0.90350 --> 0.90720
epoch: 0, iter: 4000/6250, total_iter: 4001
  [Train] loss: 0.3000, score: 0.8125
epoch: 0, iter: 4100/6250, total_iter: 4101
  [Train] loss: 0.2443, score: 0.8750
epoch: 0, iter: 4200/6250, total_iter: 4201
  [Train] loss: 0.3360, score: 0.8750
epoch: 0, iter: 4300/6250, total_iter: 4301
  [Train] loss: 0.2903, score: 0.8750
epoch: 0, iter: 4400/6250, total_iter: 4401
  [Train] loss: 0.8561, score: 0.8125

[Evaluation at iteration 4500]
  [Dev] loss: 0.3199, score: 0.9130
  🎉 Best accuracy updated: 0.90720 --> 0.91300
epoch: 0, iter: 4500/6250, total_iter: 4501
  [Train] loss: 0.4117, score: 0.8125
epoch: 0, iter: 4600/6250, total_iter: 4601
  [Train] loss: 0.3670, score: 0.8750
epoch: 0, iter: 4700/6250, total_iter: 4701
  [Train] loss: 0.3422, score: 0.8750
epoch: 0, iter: 4800/6250, total_iter: 4801
  [Train] loss: 0.6451, score: 0.8750
epoch: 0, iter: 4900/6250, total_iter: 4901
  [Train] loss: 0.3507, score: 0.8750

[Evaluation at iteration 5000]
  [Dev] loss: 0.3054, score: 0.9161
  🎉 Best accuracy updated: 0.91300 --> 0.91610
epoch: 0, iter: 5000/6250, total_iter: 5001
  [Train] loss: 0.4406, score: 0.8750
epoch: 0, iter: 5100/6250, total_iter: 5101
  [Train] loss: 0.2794, score: 0.9375
epoch: 0, iter: 5200/6250, total_iter: 5201
  [Train] loss: 0.5367, score: 0.7500
epoch: 0, iter: 5300/6250, total_iter: 5301
  [Train] loss: 0.1551, score: 1.0000
epoch: 0, iter: 5400/6250, total_iter: 5401
  [Train] loss: 0.9465, score: 0.6875

[Evaluation at iteration 5500]
  [Dev] loss: 0.2907, score: 0.9210
  🎉 Best accuracy updated: 0.91610 --> 0.92100
epoch: 0, iter: 5500/6250, total_iter: 5501
  [Train] loss: 0.5392, score: 0.7500
epoch: 0, iter: 5600/6250, total_iter: 5601
  [Train] loss: 0.4960, score: 0.7500
epoch: 0, iter: 5700/6250, total_iter: 5701
  [Train] loss: 0.2232, score: 0.9375
epoch: 0, iter: 5800/6250, total_iter: 5801
  [Train] loss: 0.8960, score: 0.8125
epoch: 0, iter: 5900/6250, total_iter: 5901
  [Train] loss: 0.2455, score: 0.9375

[Evaluation at iteration 6000]
  [Dev] loss: 0.2703, score: 0.9253
  🎉 Best accuracy updated: 0.92100 --> 0.92530
epoch: 0, iter: 6000/6250, total_iter: 6001
  [Train] loss: 0.3660, score: 0.8750
epoch: 0, iter: 6100/6250, total_iter: 6101
  [Train] loss: 0.5975, score: 0.6875
epoch: 0, iter: 6200/6250, total_iter: 6201
  [Train] loss: 0.2673, score: 0.9375
epoch: 1, iter: 0/6250, total_iter: 6251
  [Train] loss: 0.6062, score: 0.8125
epoch: 1, iter: 100/6250, total_iter: 6351
  [Train] loss: 0.4669, score: 0.8750
epoch: 1, iter: 200/6250, total_iter: 6451
  [Train] loss: 0.5903, score: 0.8125

[Evaluation at iteration 6500]
  [Dev] loss: 0.2529, score: 0.9308
  🎉 Best accuracy updated: 0.92530 --> 0.93080
epoch: 1, iter: 300/6250, total_iter: 6551
  [Train] loss: 0.1406, score: 1.0000
epoch: 1, iter: 400/6250, total_iter: 6651
  [Train] loss: 0.9665, score: 0.6250
epoch: 1, iter: 500/6250, total_iter: 6751
  [Train] loss: 0.2727, score: 0.8750
epoch: 1, iter: 600/6250, total_iter: 6851
  [Train] loss: 0.8364, score: 0.7500
epoch: 1, iter: 700/6250, total_iter: 6951
  [Train] loss: 0.1920, score: 0.9375

[Evaluation at iteration 7000]
  [Dev] loss: 0.2485, score: 0.9327
  🎉 Best accuracy updated: 0.93080 --> 0.93270
epoch: 1, iter: 800/6250, total_iter: 7051
  [Train] loss: 0.7806, score: 0.8125
epoch: 1, iter: 900/6250, total_iter: 7151
  [Train] loss: 0.6163, score: 0.6875
epoch: 1, iter: 1000/6250, total_iter: 7251
  [Train] loss: 0.3592, score: 0.9375
epoch: 1, iter: 1100/6250, total_iter: 7351
  [Train] loss: 0.1522, score: 0.9375
epoch: 1, iter: 1200/6250, total_iter: 7451
  [Train] loss: 0.7047, score: 0.8125

[Evaluation at iteration 7500]
  [Dev] loss: 0.2412, score: 0.9364
  🎉 Best accuracy updated: 0.93270 --> 0.93640
epoch: 1, iter: 1300/6250, total_iter: 7551
  [Train] loss: 0.3849, score: 0.8750
epoch: 1, iter: 1400/6250, total_iter: 7651
  [Train] loss: 0.5205, score: 0.8750
epoch: 1, iter: 1500/6250, total_iter: 7751
  [Train] loss: 0.5224, score: 0.7500
epoch: 1, iter: 1600/6250, total_iter: 7851
  [Train] loss: 0.7165, score: 0.7500
epoch: 1, iter: 1700/6250, total_iter: 7951
  [Train] loss: 0.5616, score: 0.7500

[Evaluation at iteration 8000]
  [Dev] loss: 0.2390, score: 0.9366
  🎉 Best accuracy updated: 0.93640 --> 0.93660
epoch: 1, iter: 1800/6250, total_iter: 8051
  [Train] loss: 0.5404, score: 0.8125
epoch: 1, iter: 1900/6250, total_iter: 8151
  [Train] loss: 0.2010, score: 1.0000
epoch: 1, iter: 2000/6250, total_iter: 8251
  [Train] loss: 1.0481, score: 0.8750
epoch: 1, iter: 2100/6250, total_iter: 8351
  [Train] loss: 0.3010, score: 0.8750
epoch: 1, iter: 2200/6250, total_iter: 8451
  [Train] loss: 0.5321, score: 0.9375

[Evaluation at iteration 8500]
  [Dev] loss: 0.2315, score: 0.9365
epoch: 1, iter: 2300/6250, total_iter: 8551
  [Train] loss: 0.3905, score: 0.8750
epoch: 1, iter: 2400/6250, total_iter: 8651
  [Train] loss: 0.2711, score: 0.9375
epoch: 1, iter: 2500/6250, total_iter: 8751
  [Train] loss: 0.0554, score: 1.0000
epoch: 1, iter: 2600/6250, total_iter: 8851
  [Train] loss: 0.2355, score: 0.9375
epoch: 1, iter: 2700/6250, total_iter: 8951
  [Train] loss: 0.3294, score: 0.8750

[Evaluation at iteration 9000]
  [Dev] loss: 0.2295, score: 0.9375
  🎉 Best accuracy updated: 0.93660 --> 0.93750
epoch: 1, iter: 2800/6250, total_iter: 9051
  [Train] loss: 0.1932, score: 0.9375
epoch: 1, iter: 2900/6250, total_iter: 9151
  [Train] loss: 0.1763, score: 0.9375
epoch: 1, iter: 3000/6250, total_iter: 9251
  [Train] loss: 0.4366, score: 0.8125
epoch: 1, iter: 3100/6250, total_iter: 9351
  [Train] loss: 0.6306, score: 0.8750
epoch: 1, iter: 3200/6250, total_iter: 9451
  [Train] loss: 0.2945, score: 0.8750

[Evaluation at iteration 9500]
  [Dev] loss: 0.2194, score: 0.9413
  🎉 Best accuracy updated: 0.93750 --> 0.94130
epoch: 1, iter: 3300/6250, total_iter: 9551
  [Train] loss: 0.2262, score: 0.8750
epoch: 1, iter: 3400/6250, total_iter: 9651
  [Train] loss: 0.4160, score: 0.8750
epoch: 1, iter: 3500/6250, total_iter: 9751
  [Train] loss: 0.4253, score: 0.9375
epoch: 1, iter: 3600/6250, total_iter: 9851
  [Train] loss: 0.4403, score: 0.9375
epoch: 1, iter: 3700/6250, total_iter: 9951
  [Train] loss: 0.0600, score: 1.0000

[Evaluation at iteration 10000]
  [Dev] loss: 0.2173, score: 0.9392
epoch: 1, iter: 3800/6250, total_iter: 10051
  [Train] loss: 0.3803, score: 0.9375
epoch: 1, iter: 3900/6250, total_iter: 10151
  [Train] loss: 0.4756, score: 0.8125
epoch: 1, iter: 4000/6250, total_iter: 10251
  [Train] loss: 0.2922, score: 0.9375
epoch: 1, iter: 4100/6250, total_iter: 10351
  [Train] loss: 0.4215, score: 0.8125
epoch: 1, iter: 4200/6250, total_iter: 10451
  [Train] loss: 0.1712, score: 1.0000

[Evaluation at iteration 10500]
  [Dev] loss: 0.2160, score: 0.9413
epoch: 1, iter: 4300/6250, total_iter: 10551
  [Train] loss: 0.2618, score: 0.9375
epoch: 1, iter: 4400/6250, total_iter: 10651
  [Train] loss: 0.1850, score: 1.0000
epoch: 1, iter: 4500/6250, total_iter: 10751
  [Train] loss: 0.2700, score: 0.8750
epoch: 1, iter: 4600/6250, total_iter: 10851
  [Train] loss: 0.1185, score: 1.0000
epoch: 1, iter: 4700/6250, total_iter: 10951
  [Train] loss: 0.3498, score: 0.9375

[Evaluation at iteration 11000]
  [Dev] loss: 0.2125, score: 0.9445
  🎉 Best accuracy updated: 0.94130 --> 0.94450
epoch: 1, iter: 4800/6250, total_iter: 11051
  [Train] loss: 0.1743, score: 1.0000
epoch: 1, iter: 4900/6250, total_iter: 11151
  [Train] loss: 0.4940, score: 0.8750
epoch: 1, iter: 5000/6250, total_iter: 11251
  [Train] loss: 0.2654, score: 0.8750
epoch: 1, iter: 5100/6250, total_iter: 11351
  [Train] loss: 0.6142, score: 0.8125
epoch: 1, iter: 5200/6250, total_iter: 11451
  [Train] loss: 0.1854, score: 0.9375

[Evaluation at iteration 11500]
  [Dev] loss: 0.2096, score: 0.9436
epoch: 1, iter: 5300/6250, total_iter: 11551
  [Train] loss: 0.0422, score: 1.0000
epoch: 1, iter: 5400/6250, total_iter: 11651
  [Train] loss: 0.2795, score: 0.8750
epoch: 1, iter: 5500/6250, total_iter: 11751
  [Train] loss: 0.1653, score: 1.0000
epoch: 1, iter: 5600/6250, total_iter: 11851
  [Train] loss: 0.6663, score: 0.8125
epoch: 1, iter: 5700/6250, total_iter: 11951
  [Train] loss: 0.2608, score: 0.9375

[Evaluation at iteration 12000]
  [Dev] loss: 0.2102, score: 0.9409
epoch: 1, iter: 5800/6250, total_iter: 12051
  [Train] loss: 0.2076, score: 1.0000
epoch: 1, iter: 5900/6250, total_iter: 12151
  [Train] loss: 0.3500, score: 0.8750
epoch: 1, iter: 6000/6250, total_iter: 12251
  [Train] loss: 0.4331, score: 0.8750
epoch: 1, iter: 6100/6250, total_iter: 12351
  [Train] loss: 0.3249, score: 0.9375
epoch: 1, iter: 6200/6250, total_iter: 12451
  [Train] loss: 0.3356, score: 0.8750

[Evaluation at iteration 12500]
  [Dev] loss: 0.2061, score: 0.9439
epoch: 2, iter: 0/6250, total_iter: 12501
  [Train] loss: 0.3005, score: 0.8750
epoch: 2, iter: 100/6250, total_iter: 12601
  [Train] loss: 0.2284, score: 1.0000
epoch: 2, iter: 200/6250, total_iter: 12701
  [Train] loss: 0.3327, score: 0.8750
epoch: 2, iter: 300/6250, total_iter: 12801
  [Train] loss: 0.4848, score: 0.8750
epoch: 2, iter: 400/6250, total_iter: 12901
  [Train] loss: 0.3003, score: 0.8750

[Evaluation at iteration 13000]
  [Dev] loss: 0.2044, score: 0.9437
epoch: 2, iter: 500/6250, total_iter: 13001
  [Train] loss: 0.4586, score: 0.8750
epoch: 2, iter: 600/6250, total_iter: 13101
  [Train] loss: 0.4546, score: 0.8750
epoch: 2, iter: 700/6250, total_iter: 13201
  [Train] loss: 0.6499, score: 0.6250
epoch: 2, iter: 800/6250, total_iter: 13301
  [Train] loss: 0.0684, score: 1.0000
epoch: 2, iter: 900/6250, total_iter: 13401
  [Train] loss: 0.4269, score: 0.8750

[Evaluation at iteration 13500]
  [Dev] loss: 0.2038, score: 0.9436
epoch: 2, iter: 1000/6250, total_iter: 13501
  [Train] loss: 0.1582, score: 1.0000
epoch: 2, iter: 1100/6250, total_iter: 13601
  [Train] loss: 0.4504, score: 0.9375
epoch: 2, iter: 1200/6250, total_iter: 13701
  [Train] loss: 0.1079, score: 1.0000
epoch: 2, iter: 1300/6250, total_iter: 13801
  [Train] loss: 0.3148, score: 0.9375
epoch: 2, iter: 1400/6250, total_iter: 13901
  [Train] loss: 0.6310, score: 0.9375

[Evaluation at iteration 14000]
  [Dev] loss: 0.2020, score: 0.9454
  🎉 Best accuracy updated: 0.94450 --> 0.94540
epoch: 2, iter: 1500/6250, total_iter: 14001
  [Train] loss: 0.9892, score: 0.6875
epoch: 2, iter: 1600/6250, total_iter: 14101
  [Train] loss: 0.3073, score: 0.9375
epoch: 2, iter: 1700/6250, total_iter: 14201
  [Train] loss: 0.2999, score: 0.9375
epoch: 2, iter: 1800/6250, total_iter: 14301
  [Train] loss: 0.4121, score: 0.8750
epoch: 2, iter: 1900/6250, total_iter: 14401
  [Train] loss: 0.5194, score: 0.8125

[Evaluation at iteration 14500]
  [Dev] loss: 0.2025, score: 0.9442
epoch: 2, iter: 2000/6250, total_iter: 14501
  [Train] loss: 0.4044, score: 0.9375
epoch: 2, iter: 2100/6250, total_iter: 14601
  [Train] loss: 0.0623, score: 1.0000
epoch: 2, iter: 2200/6250, total_iter: 14701
  [Train] loss: 0.3139, score: 0.9375
epoch: 2, iter: 2300/6250, total_iter: 14801
  [Train] loss: 0.3491, score: 0.8750
epoch: 2, iter: 2400/6250, total_iter: 14901
  [Train] loss: 0.3235, score: 0.8750

[Evaluation at iteration 15000]
  [Dev] loss: 0.2006, score: 0.9449
epoch: 2, iter: 2500/6250, total_iter: 15001
  [Train] loss: 0.1010, score: 1.0000
epoch: 2, iter: 2600/6250, total_iter: 15101
  [Train] loss: 0.1713, score: 1.0000
epoch: 2, iter: 2700/6250, total_iter: 15201
  [Train] loss: 0.0612, score: 1.0000
epoch: 2, iter: 2800/6250, total_iter: 15301
  [Train] loss: 0.0873, score: 1.0000
epoch: 2, iter: 2900/6250, total_iter: 15401
  [Train] loss: 0.3742, score: 0.8750

[Evaluation at iteration 15500]
  [Dev] loss: 0.1997, score: 0.9448
epoch: 2, iter: 3000/6250, total_iter: 15501
  [Train] loss: 0.3648, score: 0.8750
epoch: 2, iter: 3100/6250, total_iter: 15601
  [Train] loss: 0.5436, score: 0.9375
epoch: 2, iter: 3200/6250, total_iter: 15701
  [Train] loss: 0.1108, score: 0.9375
epoch: 2, iter: 3300/6250, total_iter: 15801
  [Train] loss: 0.2944, score: 0.8750
epoch: 2, iter: 3400/6250, total_iter: 15901
  [Train] loss: 0.1246, score: 1.0000

[Evaluation at iteration 16000]
  [Dev] loss: 0.1992, score: 0.9470
  🎉 Best accuracy updated: 0.94540 --> 0.94700
epoch: 2, iter: 3500/6250, total_iter: 16001
  [Train] loss: 0.4266, score: 0.8750
epoch: 2, iter: 3600/6250, total_iter: 16101
  [Train] loss: 0.1000, score: 1.0000
epoch: 2, iter: 3700/6250, total_iter: 16201
  [Train] loss: 0.2934, score: 0.8750
epoch: 2, iter: 3800/6250, total_iter: 16301
  [Train] loss: 0.1497, score: 0.9375
epoch: 2, iter: 3900/6250, total_iter: 16401
  [Train] loss: 0.3621, score: 0.8750

[Evaluation at iteration 16500]
  [Dev] loss: 0.1970, score: 0.9460
epoch: 2, iter: 4000/6250, total_iter: 16501
  [Train] loss: 0.1446, score: 0.9375
epoch: 2, iter: 4100/6250, total_iter: 16601
  [Train] loss: 0.2662, score: 0.9375
epoch: 2, iter: 4200/6250, total_iter: 16701
  [Train] loss: 0.4317, score: 0.8750
epoch: 2, iter: 4300/6250, total_iter: 16801
  [Train] loss: 0.5932, score: 0.7500
epoch: 2, iter: 4400/6250, total_iter: 16901
  [Train] loss: 0.1061, score: 1.0000

[Evaluation at iteration 17000]
  [Dev] loss: 0.1957, score: 0.9474
  🎉 Best accuracy updated: 0.94700 --> 0.94740
epoch: 2, iter: 4500/6250, total_iter: 17001
  [Train] loss: 0.4410, score: 0.8750
epoch: 2, iter: 4600/6250, total_iter: 17101
  [Train] loss: 0.2627, score: 0.9375
epoch: 2, iter: 4700/6250, total_iter: 17201
  [Train] loss: 0.1127, score: 1.0000
epoch: 2, iter: 4800/6250, total_iter: 17301
  [Train] loss: 0.1316, score: 1.0000
epoch: 2, iter: 4900/6250, total_iter: 17401
  [Train] loss: 0.1723, score: 0.9375

[Evaluation at iteration 17500]
  [Dev] loss: 0.1946, score: 0.9473
epoch: 2, iter: 5000/6250, total_iter: 17501
  [Train] loss: 0.6958, score: 0.8125
epoch: 2, iter: 5100/6250, total_iter: 17601
  [Train] loss: 0.8821, score: 0.8125
epoch: 2, iter: 5200/6250, total_iter: 17701
  [Train] loss: 0.6586, score: 0.7500
epoch: 2, iter: 5300/6250, total_iter: 17801
  [Train] loss: 0.1530, score: 0.9375
epoch: 2, iter: 5400/6250, total_iter: 17901
  [Train] loss: 0.2953, score: 0.8750

[Evaluation at iteration 18000]
  [Dev] loss: 0.1939, score: 0.9474
epoch: 2, iter: 5500/6250, total_iter: 18001
  [Train] loss: 0.4027, score: 0.8750
epoch: 2, iter: 5600/6250, total_iter: 18101
  [Train] loss: 0.0716, score: 1.0000
epoch: 2, iter: 5700/6250, total_iter: 18201
  [Train] loss: 0.4526, score: 0.8125
epoch: 2, iter: 5800/6250, total_iter: 18301
  [Train] loss: 0.3862, score: 0.8750
epoch: 2, iter: 5900/6250, total_iter: 18401
  [Train] loss: 0.3562, score: 0.8750

[Evaluation at iteration 18500]
  [Dev] loss: 0.1936, score: 0.9468
epoch: 2, iter: 6000/6250, total_iter: 18501
  [Train] loss: 0.1810, score: 0.9375
epoch: 2, iter: 6100/6250, total_iter: 18601
  [Train] loss: 0.0827, score: 1.0000
epoch: 2, iter: 6200/6250, total_iter: 18701
  [Train] loss: 0.2016, score: 0.9375
epoch: 3, iter: 0/6250, total_iter: 18751
  [Train] loss: 0.2300, score: 0.9375
epoch: 3, iter: 100/6250, total_iter: 18851
  [Train] loss: 0.1785, score: 0.9375
epoch: 3, iter: 200/6250, total_iter: 18951
  [Train] loss: 0.3587, score: 0.9375

[Evaluation at iteration 19000]
  [Dev] loss: 0.1919, score: 0.9483
  🎉 Best accuracy updated: 0.94740 --> 0.94830
epoch: 3, iter: 300/6250, total_iter: 19051
  [Train] loss: 0.2125, score: 0.9375
epoch: 3, iter: 400/6250, total_iter: 19151
  [Train] loss: 0.2297, score: 0.9375
epoch: 3, iter: 500/6250, total_iter: 19251
  [Train] loss: 0.3223, score: 0.8750
epoch: 3, iter: 600/6250, total_iter: 19351
  [Train] loss: 0.0873, score: 1.0000
epoch: 3, iter: 700/6250, total_iter: 19451
  [Train] loss: 0.1638, score: 0.9375

[Evaluation at iteration 19500]
  [Dev] loss: 0.1906, score: 0.9483
epoch: 3, iter: 800/6250, total_iter: 19551
  [Train] loss: 0.3616, score: 0.8750
epoch: 3, iter: 900/6250, total_iter: 19651
  [Train] loss: 0.2544, score: 0.9375
epoch: 3, iter: 1000/6250, total_iter: 19751
  [Train] loss: 0.4186, score: 0.8750
epoch: 3, iter: 1100/6250, total_iter: 19851
  [Train] loss: 0.2049, score: 0.9375
epoch: 3, iter: 1200/6250, total_iter: 19951
  [Train] loss: 0.3446, score: 0.8750

[Evaluation at iteration 20000]
  [Dev] loss: 0.1908, score: 0.9476
epoch: 3, iter: 1300/6250, total_iter: 20051
  [Train] loss: 0.3371, score: 0.9375
epoch: 3, iter: 1400/6250, total_iter: 20151
  [Train] loss: 0.1750, score: 0.9375
epoch: 3, iter: 1500/6250, total_iter: 20251
  [Train] loss: 0.1850, score: 0.9375
epoch: 3, iter: 1600/6250, total_iter: 20351
  [Train] loss: 0.0764, score: 1.0000
epoch: 3, iter: 1700/6250, total_iter: 20451
  [Train] loss: 0.1115, score: 1.0000

[Evaluation at iteration 20500]
  [Dev] loss: 0.1893, score: 0.9478
epoch: 3, iter: 1800/6250, total_iter: 20551
  [Train] loss: 0.6413, score: 0.8125
epoch: 3, iter: 1900/6250, total_iter: 20651
  [Train] loss: 0.2283, score: 0.9375
epoch: 3, iter: 2000/6250, total_iter: 20751
  [Train] loss: 0.2150, score: 0.9375
epoch: 3, iter: 2100/6250, total_iter: 20851
  [Train] loss: 0.2066, score: 0.8750
epoch: 3, iter: 2200/6250, total_iter: 20951
  [Train] loss: 0.1514, score: 1.0000

[Evaluation at iteration 21000]
  [Dev] loss: 0.1878, score: 0.9483
epoch: 3, iter: 2300/6250, total_iter: 21051
  [Train] loss: 0.3949, score: 0.8750
epoch: 3, iter: 2400/6250, total_iter: 21151
  [Train] loss: 0.4395, score: 0.8750
epoch: 3, iter: 2500/6250, total_iter: 21251
  [Train] loss: 0.3802, score: 0.8750
epoch: 3, iter: 2600/6250, total_iter: 21351
  [Train] loss: 0.2793, score: 0.9375
epoch: 3, iter: 2700/6250, total_iter: 21451
  [Train] loss: 0.2568, score: 0.9375

[Evaluation at iteration 21500]
  [Dev] loss: 0.1881, score: 0.9477
epoch: 3, iter: 2800/6250, total_iter: 21551
  [Train] loss: 0.1677, score: 0.9375
epoch: 3, iter: 2900/6250, total_iter: 21651
  [Train] loss: 0.1183, score: 1.0000
epoch: 3, iter: 3000/6250, total_iter: 21751
  [Train] loss: 0.0351, score: 1.0000
epoch: 3, iter: 3100/6250, total_iter: 21851
  [Train] loss: 0.0790, score: 1.0000
epoch: 3, iter: 3200/6250, total_iter: 21951
  [Train] loss: 0.3975, score: 0.8750

[Evaluation at iteration 22000]
  [Dev] loss: 0.1872, score: 0.9481
epoch: 3, iter: 3300/6250, total_iter: 22051
  [Train] loss: 0.1209, score: 1.0000
epoch: 3, iter: 3400/6250, total_iter: 22151
  [Train] loss: 0.2512, score: 0.9375
epoch: 3, iter: 3500/6250, total_iter: 22251
  [Train] loss: 0.3248, score: 0.8750
epoch: 3, iter: 3600/6250, total_iter: 22351
  [Train] loss: 0.1324, score: 1.0000
epoch: 3, iter: 3700/6250, total_iter: 22451
  [Train] loss: 0.0834, score: 1.0000

[Evaluation at iteration 22500]
  [Dev] loss: 0.1855, score: 0.9494
  🎉 Best accuracy updated: 0.94830 --> 0.94940
epoch: 3, iter: 3800/6250, total_iter: 22551
  [Train] loss: 0.8110, score: 0.8125
epoch: 3, iter: 3900/6250, total_iter: 22651
  [Train] loss: 0.0530, score: 1.0000
epoch: 3, iter: 4000/6250, total_iter: 22751
  [Train] loss: 0.6471, score: 0.7500
epoch: 3, iter: 4100/6250, total_iter: 22851
  [Train] loss: 0.1973, score: 0.9375
epoch: 3, iter: 4200/6250, total_iter: 22951
  [Train] loss: 0.2084, score: 0.9375

[Evaluation at iteration 23000]
  [Dev] loss: 0.1866, score: 0.9482
epoch: 3, iter: 4300/6250, total_iter: 23051
  [Train] loss: 0.0597, score: 1.0000
epoch: 3, iter: 4400/6250, total_iter: 23151
  [Train] loss: 0.0891, score: 1.0000
epoch: 3, iter: 4500/6250, total_iter: 23251
  [Train] loss: 0.4101, score: 0.8750
epoch: 3, iter: 4600/6250, total_iter: 23351
  [Train] loss: 0.3343, score: 0.9375
epoch: 3, iter: 4700/6250, total_iter: 23451
  [Train] loss: 0.2578, score: 0.8750

[Evaluation at iteration 23500]
  [Dev] loss: 0.1854, score: 0.9475
epoch: 3, iter: 4800/6250, total_iter: 23551
  [Train] loss: 0.3941, score: 0.8750
epoch: 3, iter: 4900/6250, total_iter: 23651
  [Train] loss: 0.7174, score: 0.8125
epoch: 3, iter: 5000/6250, total_iter: 23751
  [Train] loss: 0.2396, score: 0.8750
epoch: 3, iter: 5100/6250, total_iter: 23851
  [Train] loss: 0.4120, score: 0.8750
epoch: 3, iter: 5200/6250, total_iter: 23951
  [Train] loss: 0.2911, score: 0.9375

[Evaluation at iteration 24000]
  [Dev] loss: 0.1832, score: 0.9491
epoch: 3, iter: 5300/6250, total_iter: 24051
  [Train] loss: 0.1862, score: 0.8750
epoch: 3, iter: 5400/6250, total_iter: 24151
  [Train] loss: 0.2468, score: 0.9375
epoch: 3, iter: 5500/6250, total_iter: 24251
  [Train] loss: 0.2352, score: 0.9375
epoch: 3, iter: 5600/6250, total_iter: 24351
  [Train] loss: 0.2667, score: 0.9375
epoch: 3, iter: 5700/6250, total_iter: 24451
  [Train] loss: 0.3625, score: 0.9375

[Evaluation at iteration 24500]
  [Dev] loss: 0.1821, score: 0.9503
  🎉 Best accuracy updated: 0.94940 --> 0.95030
epoch: 3, iter: 5800/6250, total_iter: 24551
  [Train] loss: 0.1335, score: 0.9375
epoch: 3, iter: 5900/6250, total_iter: 24651
  [Train] loss: 0.3059, score: 0.8750
epoch: 3, iter: 6000/6250, total_iter: 24751
  [Train] loss: 0.0971, score: 1.0000
epoch: 3, iter: 6100/6250, total_iter: 24851
  [Train] loss: 0.1710, score: 0.9375
epoch: 3, iter: 6200/6250, total_iter: 24951
  [Train] loss: 0.7434, score: 0.8125

[Evaluation at iteration 25000]
  [Dev] loss: 0.1817, score: 0.9497
epoch: 4, iter: 0/6250, total_iter: 25001
  [Train] loss: 0.1805, score: 0.9375
epoch: 4, iter: 100/6250, total_iter: 25101
  [Train] loss: 0.2971, score: 0.9375
epoch: 4, iter: 200/6250, total_iter: 25201
  [Train] loss: 0.2872, score: 0.8750
epoch: 4, iter: 300/6250, total_iter: 25301
  [Train] loss: 0.1337, score: 0.9375
epoch: 4, iter: 400/6250, total_iter: 25401
  [Train] loss: 0.2285, score: 0.9375

[Evaluation at iteration 25500]
  [Dev] loss: 0.1823, score: 0.9496
epoch: 4, iter: 500/6250, total_iter: 25501
  [Train] loss: 0.1751, score: 0.9375
epoch: 4, iter: 600/6250, total_iter: 25601
  [Train] loss: 0.1108, score: 1.0000
epoch: 4, iter: 700/6250, total_iter: 25701
  [Train] loss: 0.1503, score: 1.0000
epoch: 4, iter: 800/6250, total_iter: 25801
  [Train] loss: 0.1274, score: 1.0000
epoch: 4, iter: 900/6250, total_iter: 25901
  [Train] loss: 0.3919, score: 0.8750

[Evaluation at iteration 26000]
  [Dev] loss: 0.1802, score: 0.9499
epoch: 4, iter: 1000/6250, total_iter: 26001
  [Train] loss: 0.2359, score: 0.9375
epoch: 4, iter: 1100/6250, total_iter: 26101
  [Train] loss: 0.3555, score: 0.8125
epoch: 4, iter: 1200/6250, total_iter: 26201
  [Train] loss: 0.2423, score: 0.8750
epoch: 4, iter: 1300/6250, total_iter: 26301
  [Train] loss: 0.1312, score: 1.0000
epoch: 4, iter: 1400/6250, total_iter: 26401
  [Train] loss: 0.2140, score: 0.8750

[Evaluation at iteration 26500]
  [Dev] loss: 0.1797, score: 0.9505
  🎉 Best accuracy updated: 0.95030 --> 0.95050
epoch: 4, iter: 1500/6250, total_iter: 26501
  [Train] loss: 0.2466, score: 0.8750
epoch: 4, iter: 1600/6250, total_iter: 26601
  [Train] loss: 0.2288, score: 0.9375
epoch: 4, iter: 1700/6250, total_iter: 26701
  [Train] loss: 0.6231, score: 0.9375
epoch: 4, iter: 1800/6250, total_iter: 26801
  [Train] loss: 0.3369, score: 0.8750
epoch: 4, iter: 1900/6250, total_iter: 26901
  [Train] loss: 0.1091, score: 1.0000

[Evaluation at iteration 27000]
  [Dev] loss: 0.1788, score: 0.9505
epoch: 4, iter: 2000/6250, total_iter: 27001
  [Train] loss: 0.1312, score: 1.0000
epoch: 4, iter: 2100/6250, total_iter: 27101
  [Train] loss: 0.1277, score: 0.9375
epoch: 4, iter: 2200/6250, total_iter: 27201
  [Train] loss: 0.0863, score: 1.0000
epoch: 4, iter: 2300/6250, total_iter: 27301
  [Train] loss: 0.1222, score: 1.0000
epoch: 4, iter: 2400/6250, total_iter: 27401
  [Train] loss: 0.1332, score: 0.9375

[Evaluation at iteration 27500]
  [Dev] loss: 0.1776, score: 0.9503
epoch: 4, iter: 2500/6250, total_iter: 27501
  [Train] loss: 0.8577, score: 0.8125
epoch: 4, iter: 2600/6250, total_iter: 27601
  [Train] loss: 0.1863, score: 0.8750
epoch: 4, iter: 2700/6250, total_iter: 27701
  [Train] loss: 0.3357, score: 0.8750
epoch: 4, iter: 2800/6250, total_iter: 27801
  [Train] loss: 0.0857, score: 1.0000
epoch: 4, iter: 2900/6250, total_iter: 27901
  [Train] loss: 0.5021, score: 0.8750

[Evaluation at iteration 28000]
  [Dev] loss: 0.1770, score: 0.9516
  🎉 Best accuracy updated: 0.95050 --> 0.95160
epoch: 4, iter: 3000/6250, total_iter: 28001
  [Train] loss: 0.1421, score: 1.0000
epoch: 4, iter: 3100/6250, total_iter: 28101
  [Train] loss: 0.5438, score: 0.8125
epoch: 4, iter: 3200/6250, total_iter: 28201
  [Train] loss: 0.4104, score: 0.8750
epoch: 4, iter: 3300/6250, total_iter: 28301
  [Train] loss: 0.3279, score: 0.8750
epoch: 4, iter: 3400/6250, total_iter: 28401
  [Train] loss: 0.2117, score: 0.9375

[Evaluation at iteration 28500]
  [Dev] loss: 0.1765, score: 0.9518
  🎉 Best accuracy updated: 0.95160 --> 0.95180
epoch: 4, iter: 3500/6250, total_iter: 28501
  [Train] loss: 0.1884, score: 1.0000
epoch: 4, iter: 3600/6250, total_iter: 28601
  [Train] loss: 0.1402, score: 1.0000
epoch: 4, iter: 3700/6250, total_iter: 28701
  [Train] loss: 0.2299, score: 0.9375
epoch: 4, iter: 3800/6250, total_iter: 28801
  [Train] loss: 0.0314, score: 1.0000
epoch: 4, iter: 3900/6250, total_iter: 28901
  [Train] loss: 0.5859, score: 0.7500

[Evaluation at iteration 29000]
  [Dev] loss: 0.1755, score: 0.9520
  🎉 Best accuracy updated: 0.95180 --> 0.95200
epoch: 4, iter: 4000/6250, total_iter: 29001
  [Train] loss: 0.1686, score: 0.9375
epoch: 4, iter: 4100/6250, total_iter: 29101
  [Train] loss: 0.2138, score: 0.8750
epoch: 4, iter: 4200/6250, total_iter: 29201
  [Train] loss: 0.4845, score: 0.8750
epoch: 4, iter: 4300/6250, total_iter: 29301
  [Train] loss: 0.6464, score: 0.7500
epoch: 4, iter: 4400/6250, total_iter: 29401
  [Train] loss: 0.1079, score: 1.0000

[Evaluation at iteration 29500]
  [Dev] loss: 0.1753, score: 0.9516
epoch: 4, iter: 4500/6250, total_iter: 29501
  [Train] loss: 0.6763, score: 0.8750
epoch: 4, iter: 4600/6250, total_iter: 29601
  [Train] loss: 0.1827, score: 0.9375
epoch: 4, iter: 4700/6250, total_iter: 29701
  [Train] loss: 0.5455, score: 0.8125
epoch: 4, iter: 4800/6250, total_iter: 29801
  [Train] loss: 0.2323, score: 0.8750
epoch: 4, iter: 4900/6250, total_iter: 29901
  [Train] loss: 0.5386, score: 0.8750

[Evaluation at iteration 30000]
  [Dev] loss: 0.1739, score: 0.9513
epoch: 4, iter: 5000/6250, total_iter: 30001
  [Train] loss: 0.1298, score: 1.0000
epoch: 4, iter: 5100/6250, total_iter: 30101
  [Train] loss: 0.3677, score: 0.9375
epoch: 4, iter: 5200/6250, total_iter: 30201
  [Train] loss: 0.1777, score: 1.0000
epoch: 4, iter: 5300/6250, total_iter: 30301
  [Train] loss: 0.2594, score: 0.8750
epoch: 4, iter: 5400/6250, total_iter: 30401
  [Train] loss: 0.1961, score: 0.9375

[Evaluation at iteration 30500]
  [Dev] loss: 0.1729, score: 0.9518
epoch: 4, iter: 5500/6250, total_iter: 30501
  [Train] loss: 0.3347, score: 0.8125
epoch: 4, iter: 5600/6250, total_iter: 30601
  [Train] loss: 0.2283, score: 0.9375
epoch: 4, iter: 5700/6250, total_iter: 30701
  [Train] loss: 0.1579, score: 1.0000
epoch: 4, iter: 5800/6250, total_iter: 30801
  [Train] loss: 0.2687, score: 0.9375
epoch: 4, iter: 5900/6250, total_iter: 30901
  [Train] loss: 0.1887, score: 0.9375

[Evaluation at iteration 31000]
  [Dev] loss: 0.1726, score: 0.9526
  🎉 Best accuracy updated: 0.95200 --> 0.95260
epoch: 4, iter: 6000/6250, total_iter: 31001
  [Train] loss: 0.0702, score: 1.0000
epoch: 4, iter: 6100/6250, total_iter: 31101
  [Train] loss: 0.2980, score: 0.8750
epoch: 4, iter: 6200/6250, total_iter: 31201
  [Train] loss: 0.0956, score: 1.0000

==================================================
Training completed! Best validation accuracy: 0.9526
==================================================
Best validation accuracy with translation augmentation: 0.9526 
```


## MultiStepLR, rotateCNN
```
PS C:\Users\吴羽茜\Desktop\Project1-2026\PJ1\codes> python train_rotate.py
Creating augmented dataset with rotation...
Original training samples: 50000
Augmented training samples: 100000
epoch: 0, iter: 0/6250, total_iter: 1
  [Train] loss: 2.3034, score: 0.0625
epoch: 0, iter: 100/6250, total_iter: 101
  [Train] loss: 2.3007, score: 0.1250
epoch: 0, iter: 200/6250, total_iter: 201
  [Train] loss: 2.2943, score: 0.3125
epoch: 0, iter: 300/6250, total_iter: 301
  [Train] loss: 2.2928, score: 0.6250
epoch: 0, iter: 400/6250, total_iter: 401
  [Train] loss: 2.2826, score: 0.3750

[Evaluation at iteration 500]
  [Dev] loss: 2.2681, score: 0.4851
  🎉 Best accuracy updated: 0.00000 --> 0.48510
epoch: 0, iter: 500/6250, total_iter: 501
  [Train] loss: 2.2731, score: 0.3125
epoch: 0, iter: 600/6250, total_iter: 601
  [Train] loss: 2.2516, score: 0.6250
epoch: 0, iter: 700/6250, total_iter: 701
  [Train] loss: 2.2098, score: 0.5625
epoch: 0, iter: 800/6250, total_iter: 801
  [Train] loss: 2.1068, score: 0.6250
epoch: 0, iter: 900/6250, total_iter: 901
  [Train] loss: 1.9578, score: 0.5000

[Evaluation at iteration 1000]
  [Dev] loss: 1.5964, score: 0.6943
  🎉 Best accuracy updated: 0.48510 --> 0.69430
epoch: 0, iter: 1000/6250, total_iter: 1001
  [Train] loss: 1.5533, score: 0.7500
epoch: 0, iter: 1100/6250, total_iter: 1101
  [Train] loss: 1.2111, score: 0.8750
epoch: 0, iter: 1200/6250, total_iter: 1201
  [Train] loss: 1.2689, score: 0.6875
epoch: 0, iter: 1300/6250, total_iter: 1301
  [Train] loss: 0.8200, score: 0.6875
epoch: 0, iter: 1400/6250, total_iter: 1401
  [Train] loss: 0.9794, score: 0.6250

[Evaluation at iteration 1500]
  [Dev] loss: 0.5611, score: 0.8503
  🎉 Best accuracy updated: 0.69430 --> 0.85030
epoch: 0, iter: 1500/6250, total_iter: 1501
  [Train] loss: 0.5058, score: 0.8750
epoch: 0, iter: 1600/6250, total_iter: 1601
  [Train] loss: 0.8354, score: 0.6875
epoch: 0, iter: 1700/6250, total_iter: 1701
  [Train] loss: 0.2609, score: 0.9375
epoch: 0, iter: 1800/6250, total_iter: 1801
  [Train] loss: 0.4657, score: 0.8750
epoch: 0, iter: 1900/6250, total_iter: 1901
  [Train] loss: 0.4139, score: 0.8750

[Evaluation at iteration 2000]
  [Dev] loss: 0.4162, score: 0.8873
  🎉 Best accuracy updated: 0.85030 --> 0.88730
epoch: 0, iter: 2000/6250, total_iter: 2001
  [Train] loss: 0.1321, score: 1.0000
epoch: 0, iter: 2100/6250, total_iter: 2101
  [Train] loss: 0.1854, score: 0.8750
epoch: 0, iter: 2200/6250, total_iter: 2201
  [Train] loss: 0.6492, score: 0.8125
epoch: 0, iter: 2300/6250, total_iter: 2301
  [Train] loss: 0.5802, score: 0.9375
epoch: 0, iter: 2400/6250, total_iter: 2401
  [Train] loss: 0.2603, score: 0.8750

[Evaluation at iteration 2500]
  [Dev] loss: 0.3753, score: 0.8887
  🎉 Best accuracy updated: 0.88730 --> 0.88870
epoch: 0, iter: 2500/6250, total_iter: 2501
  [Train] loss: 0.1788, score: 0.9375
epoch: 0, iter: 2600/6250, total_iter: 2601
  [Train] loss: 0.4865, score: 0.8125
epoch: 0, iter: 2700/6250, total_iter: 2701
  [Train] loss: 0.6657, score: 0.9375
epoch: 0, iter: 2800/6250, total_iter: 2801
  [Train] loss: 0.2196, score: 0.9375
epoch: 0, iter: 2900/6250, total_iter: 2901
  [Train] loss: 0.1798, score: 0.9375

[Evaluation at iteration 3000]
  [Dev] loss: 0.3396, score: 0.9022
  🎉 Best accuracy updated: 0.88870 --> 0.90220
epoch: 0, iter: 3000/6250, total_iter: 3001
  [Train] loss: 0.1826, score: 1.0000
epoch: 0, iter: 3100/6250, total_iter: 3101
  [Train] loss: 0.0839, score: 1.0000
epoch: 0, iter: 3200/6250, total_iter: 3201
  [Train] loss: 0.2554, score: 0.9375
epoch: 0, iter: 3300/6250, total_iter: 3301
  [Train] loss: 0.4587, score: 0.7500
epoch: 0, iter: 3400/6250, total_iter: 3401
  [Train] loss: 0.3152, score: 0.9375

[Evaluation at iteration 3500]
  [Dev] loss: 0.3203, score: 0.9064
  🎉 Best accuracy updated: 0.90220 --> 0.90640
epoch: 0, iter: 3500/6250, total_iter: 3501
  [Train] loss: 0.4918, score: 0.8750
epoch: 0, iter: 3600/6250, total_iter: 3601
  [Train] loss: 0.0648, score: 1.0000
epoch: 0, iter: 3700/6250, total_iter: 3701
  [Train] loss: 0.1685, score: 1.0000
epoch: 0, iter: 3800/6250, total_iter: 3801
  [Train] loss: 0.2815, score: 0.8750
epoch: 0, iter: 3900/6250, total_iter: 3901
  [Train] loss: 0.3259, score: 0.9375

[Evaluation at iteration 4000]
  [Dev] loss: 0.3130, score: 0.9103
  🎉 Best accuracy updated: 0.90640 --> 0.91030
epoch: 0, iter: 4000/6250, total_iter: 4001
  [Train] loss: 0.4052, score: 0.8750
epoch: 0, iter: 4100/6250, total_iter: 4101
  [Train] loss: 0.2921, score: 0.9375
epoch: 0, iter: 4200/6250, total_iter: 4201
  [Train] loss: 0.1898, score: 1.0000
epoch: 0, iter: 4300/6250, total_iter: 4301
  [Train] loss: 0.3868, score: 0.8750
epoch: 0, iter: 4400/6250, total_iter: 4401
  [Train] loss: 0.1785, score: 0.9375

[Evaluation at iteration 4500]
  [Dev] loss: 0.3019, score: 0.9136
  🎉 Best accuracy updated: 0.91030 --> 0.91360
epoch: 0, iter: 4500/6250, total_iter: 4501
  [Train] loss: 0.0624, score: 1.0000
epoch: 0, iter: 4600/6250, total_iter: 4601
  [Train] loss: 0.2820, score: 0.8750
epoch: 0, iter: 4700/6250, total_iter: 4701
  [Train] loss: 0.5527, score: 0.8125
epoch: 0, iter: 4800/6250, total_iter: 4801
  [Train] loss: 0.2988, score: 0.9375
epoch: 0, iter: 4900/6250, total_iter: 4901
  [Train] loss: 0.4797, score: 0.8125

[Evaluation at iteration 5000]
  [Dev] loss: 0.2940, score: 0.9149
  🎉 Best accuracy updated: 0.91360 --> 0.91490
epoch: 0, iter: 5000/6250, total_iter: 5001
  [Train] loss: 0.0892, score: 1.0000
epoch: 0, iter: 5100/6250, total_iter: 5101
  [Train] loss: 0.2977, score: 0.8750
epoch: 0, iter: 5200/6250, total_iter: 5201
  [Train] loss: 0.6252, score: 0.9375
epoch: 0, iter: 5300/6250, total_iter: 5301
  [Train] loss: 0.2247, score: 1.0000
epoch: 0, iter: 5400/6250, total_iter: 5401
  [Train] loss: 0.3203, score: 0.8750

[Evaluation at iteration 5500]
  [Dev] loss: 0.2840, score: 0.9198
  🎉 Best accuracy updated: 0.91490 --> 0.91980
epoch: 0, iter: 5500/6250, total_iter: 5501
  [Train] loss: 0.0908, score: 1.0000
epoch: 0, iter: 5600/6250, total_iter: 5601
  [Train] loss: 0.5978, score: 0.8750
epoch: 0, iter: 5700/6250, total_iter: 5701
  [Train] loss: 0.2658, score: 0.9375
epoch: 0, iter: 5800/6250, total_iter: 5801
  [Train] loss: 0.1849, score: 0.9375
epoch: 0, iter: 5900/6250, total_iter: 5901
  [Train] loss: 0.4153, score: 0.9375

[Evaluation at iteration 6000]
  [Dev] loss: 0.2766, score: 0.9222
  🎉 Best accuracy updated: 0.91980 --> 0.92220
epoch: 0, iter: 6000/6250, total_iter: 6001
  [Train] loss: 0.1129, score: 1.0000
epoch: 0, iter: 6100/6250, total_iter: 6101
  [Train] loss: 0.1408, score: 1.0000
epoch: 0, iter: 6200/6250, total_iter: 6201
  [Train] loss: 0.0354, score: 1.0000
epoch: 1, iter: 0/6250, total_iter: 6251
  [Train] loss: 0.2635, score: 0.8750
epoch: 1, iter: 100/6250, total_iter: 6351
  [Train] loss: 0.2778, score: 0.8750
epoch: 1, iter: 200/6250, total_iter: 6451
  [Train] loss: 0.4516, score: 0.8750

[Evaluation at iteration 6500]
  [Dev] loss: 0.2694, score: 0.9242
  🎉 Best accuracy updated: 0.92220 --> 0.92420
epoch: 1, iter: 300/6250, total_iter: 6551
  [Train] loss: 0.0520, score: 1.0000
epoch: 1, iter: 400/6250, total_iter: 6651
  [Train] loss: 0.1514, score: 0.9375
epoch: 1, iter: 500/6250, total_iter: 6751
  [Train] loss: 0.0399, score: 1.0000
epoch: 1, iter: 600/6250, total_iter: 6851
  [Train] loss: 0.2402, score: 0.8750
epoch: 1, iter: 700/6250, total_iter: 6951
  [Train] loss: 0.0775, score: 1.0000

[Evaluation at iteration 7000]
  [Dev] loss: 0.2641, score: 0.9261
  🎉 Best accuracy updated: 0.92420 --> 0.92610
epoch: 1, iter: 800/6250, total_iter: 7051
  [Train] loss: 0.3272, score: 0.9375
epoch: 1, iter: 900/6250, total_iter: 7151
  [Train] loss: 0.5358, score: 0.8750
epoch: 1, iter: 1000/6250, total_iter: 7251
  [Train] loss: 0.1279, score: 1.0000
epoch: 1, iter: 1100/6250, total_iter: 7351
  [Train] loss: 0.0944, score: 1.0000
epoch: 1, iter: 1200/6250, total_iter: 7451
  [Train] loss: 0.2701, score: 0.9375

[Evaluation at iteration 7500]
  [Dev] loss: 0.2644, score: 0.9243
epoch: 1, iter: 1300/6250, total_iter: 7551
  [Train] loss: 0.8214, score: 0.7500
epoch: 1, iter: 1400/6250, total_iter: 7651
  [Train] loss: 0.3023, score: 0.8750
epoch: 1, iter: 1500/6250, total_iter: 7751
  [Train] loss: 0.2664, score: 0.9375
epoch: 1, iter: 1600/6250, total_iter: 7851
  [Train] loss: 0.2814, score: 0.8750
epoch: 1, iter: 1700/6250, total_iter: 7951
  [Train] loss: 0.8655, score: 0.8125

[Evaluation at iteration 8000]
  [Dev] loss: 0.2572, score: 0.9283
  🎉 Best accuracy updated: 0.92610 --> 0.92830
epoch: 1, iter: 1800/6250, total_iter: 8051
  [Train] loss: 0.3156, score: 0.8750
epoch: 1, iter: 1900/6250, total_iter: 8151
  [Train] loss: 0.2907, score: 0.8750
epoch: 1, iter: 2000/6250, total_iter: 8251
  [Train] loss: 0.1456, score: 0.9375
epoch: 1, iter: 2100/6250, total_iter: 8351
  [Train] loss: 0.4096, score: 0.8125
epoch: 1, iter: 2200/6250, total_iter: 8451
  [Train] loss: 0.1353, score: 1.0000

[Evaluation at iteration 8500]
  [Dev] loss: 0.2550, score: 0.9275
epoch: 1, iter: 2300/6250, total_iter: 8551
  [Train] loss: 0.2462, score: 0.9375
epoch: 1, iter: 2400/6250, total_iter: 8651
  [Train] loss: 0.2006, score: 0.9375
epoch: 1, iter: 2500/6250, total_iter: 8751
  [Train] loss: 0.4998, score: 0.8125
epoch: 1, iter: 2600/6250, total_iter: 8851
  [Train] loss: 0.1053, score: 0.9375
epoch: 1, iter: 2700/6250, total_iter: 8951
  [Train] loss: 0.2882, score: 0.8750

[Evaluation at iteration 9000]
  [Dev] loss: 0.2503, score: 0.9305
  🎉 Best accuracy updated: 0.92830 --> 0.93050
epoch: 1, iter: 2800/6250, total_iter: 9051
  [Train] loss: 0.2161, score: 0.9375
epoch: 1, iter: 2900/6250, total_iter: 9151
  [Train] loss: 0.1512, score: 1.0000
epoch: 1, iter: 3000/6250, total_iter: 9251
  [Train] loss: 0.2020, score: 1.0000
epoch: 1, iter: 3100/6250, total_iter: 9351
  [Train] loss: 0.2228, score: 0.9375
epoch: 1, iter: 3200/6250, total_iter: 9451
  [Train] loss: 0.1279, score: 0.9375

[Evaluation at iteration 9500]
  [Dev] loss: 0.2465, score: 0.9308
  🎉 Best accuracy updated: 0.93050 --> 0.93080
epoch: 1, iter: 3300/6250, total_iter: 9551
  [Train] loss: 0.2179, score: 0.9375
epoch: 1, iter: 3400/6250, total_iter: 9651
  [Train] loss: 0.0409, score: 1.0000
epoch: 1, iter: 3500/6250, total_iter: 9751
  [Train] loss: 0.3660, score: 0.8750
epoch: 1, iter: 3600/6250, total_iter: 9851
  [Train] loss: 0.2838, score: 0.9375
epoch: 1, iter: 3700/6250, total_iter: 9951
  [Train] loss: 0.0551, score: 1.0000

[Evaluation at iteration 10000]
  [Dev] loss: 0.2437, score: 0.9307
epoch: 1, iter: 3800/6250, total_iter: 10051
  [Train] loss: 0.0831, score: 1.0000
epoch: 1, iter: 3900/6250, total_iter: 10151
  [Train] loss: 0.0289, score: 1.0000
epoch: 1, iter: 4000/6250, total_iter: 10251
  [Train] loss: 0.3911, score: 0.8750
epoch: 1, iter: 4100/6250, total_iter: 10351
  [Train] loss: 0.1264, score: 1.0000
epoch: 1, iter: 4200/6250, total_iter: 10451
  [Train] loss: 0.4130, score: 0.8750

[Evaluation at iteration 10500]
  [Dev] loss: 0.2423, score: 0.9312
  🎉 Best accuracy updated: 0.93080 --> 0.93120
epoch: 1, iter: 4300/6250, total_iter: 10551
  [Train] loss: 0.1114, score: 1.0000
epoch: 1, iter: 4400/6250, total_iter: 10651
  [Train] loss: 0.5440, score: 0.9375
epoch: 1, iter: 4500/6250, total_iter: 10751
  [Train] loss: 0.1378, score: 1.0000
epoch: 1, iter: 4600/6250, total_iter: 10851
  [Train] loss: 0.0885, score: 1.0000
epoch: 1, iter: 4700/6250, total_iter: 10951
  [Train] loss: 0.0460, score: 1.0000

[Evaluation at iteration 11000]
  [Dev] loss: 0.2412, score: 0.9313
  🎉 Best accuracy updated: 0.93120 --> 0.93130
epoch: 1, iter: 4800/6250, total_iter: 11051
  [Train] loss: 0.1129, score: 1.0000
epoch: 1, iter: 4900/6250, total_iter: 11151
  [Train] loss: 0.1468, score: 0.9375
epoch: 1, iter: 5000/6250, total_iter: 11251
  [Train] loss: 0.4815, score: 0.8750
epoch: 1, iter: 5100/6250, total_iter: 11351
  [Train] loss: 0.9583, score: 0.8750
epoch: 1, iter: 5200/6250, total_iter: 11451
  [Train] loss: 0.3322, score: 0.9375

[Evaluation at iteration 11500]
  [Dev] loss: 0.2399, score: 0.9323
  🎉 Best accuracy updated: 0.93130 --> 0.93230
epoch: 1, iter: 5300/6250, total_iter: 11551
  [Train] loss: 0.2347, score: 0.9375
epoch: 1, iter: 5400/6250, total_iter: 11651
  [Train] loss: 0.2108, score: 0.8750
epoch: 1, iter: 5500/6250, total_iter: 11751
  [Train] loss: 0.1720, score: 1.0000
epoch: 1, iter: 5600/6250, total_iter: 11851
  [Train] loss: 0.1018, score: 0.9375
epoch: 1, iter: 5700/6250, total_iter: 11951
  [Train] loss: 0.2022, score: 0.9375

[Evaluation at iteration 12000]
  [Dev] loss: 0.2383, score: 0.9322
epoch: 1, iter: 5800/6250, total_iter: 12051
  [Train] loss: 0.3365, score: 0.9375
epoch: 1, iter: 5900/6250, total_iter: 12151
  [Train] loss: 0.2783, score: 0.8750
epoch: 1, iter: 6000/6250, total_iter: 12251
  [Train] loss: 1.1712, score: 0.8125
epoch: 1, iter: 6100/6250, total_iter: 12351
  [Train] loss: 0.0527, score: 1.0000
epoch: 1, iter: 6200/6250, total_iter: 12451
  [Train] loss: 0.2878, score: 0.8750

[Evaluation at iteration 12500]
  [Dev] loss: 0.2372, score: 0.9331
  🎉 Best accuracy updated: 0.93230 --> 0.93310
epoch: 2, iter: 0/6250, total_iter: 12501
  [Train] loss: 0.2850, score: 0.8750
epoch: 2, iter: 100/6250, total_iter: 12601
  [Train] loss: 0.0480, score: 1.0000
epoch: 2, iter: 200/6250, total_iter: 12701
  [Train] loss: 0.2106, score: 0.8750
epoch: 2, iter: 300/6250, total_iter: 12801
  [Train] loss: 0.3173, score: 0.8750
epoch: 2, iter: 400/6250, total_iter: 12901
  [Train] loss: 0.5217, score: 0.8125

[Evaluation at iteration 13000]
  [Dev] loss: 0.2343, score: 0.9329
epoch: 2, iter: 500/6250, total_iter: 13001
  [Train] loss: 0.3101, score: 0.8750
epoch: 2, iter: 600/6250, total_iter: 13101
  [Train] loss: 0.0693, score: 1.0000
epoch: 2, iter: 700/6250, total_iter: 13201
  [Train] loss: 0.2531, score: 0.9375
epoch: 2, iter: 800/6250, total_iter: 13301
  [Train] loss: 0.1825, score: 0.9375
epoch: 2, iter: 900/6250, total_iter: 13401
  [Train] loss: 0.1690, score: 0.9375

[Evaluation at iteration 13500]
  [Dev] loss: 0.2334, score: 0.9343
  🎉 Best accuracy updated: 0.93310 --> 0.93430
epoch: 2, iter: 1000/6250, total_iter: 13501
  [Train] loss: 0.3096, score: 0.8750
epoch: 2, iter: 1100/6250, total_iter: 13601
  [Train] loss: 0.3595, score: 0.9375
epoch: 2, iter: 1200/6250, total_iter: 13701
  [Train] loss: 0.1565, score: 0.9375
epoch: 2, iter: 1300/6250, total_iter: 13801
  [Train] loss: 0.3353, score: 0.8750
epoch: 2, iter: 1400/6250, total_iter: 13901
  [Train] loss: 0.3276, score: 0.9375

[Evaluation at iteration 14000]
  [Dev] loss: 0.2328, score: 0.9344
  🎉 Best accuracy updated: 0.93430 --> 0.93440
epoch: 2, iter: 1500/6250, total_iter: 14001
  [Train] loss: 0.2815, score: 0.8750
epoch: 2, iter: 1600/6250, total_iter: 14101
  [Train] loss: 0.2473, score: 0.9375
epoch: 2, iter: 1700/6250, total_iter: 14201
  [Train] loss: 0.3727, score: 0.9375
epoch: 2, iter: 1800/6250, total_iter: 14301
  [Train] loss: 0.0748, score: 0.9375
epoch: 2, iter: 1900/6250, total_iter: 14401
  [Train] loss: 0.4951, score: 0.7500

[Evaluation at iteration 14500]
  [Dev] loss: 0.2325, score: 0.9336
epoch: 2, iter: 2000/6250, total_iter: 14501
  [Train] loss: 1.0048, score: 0.7500
epoch: 2, iter: 2100/6250, total_iter: 14601
  [Train] loss: 0.0248, score: 1.0000
epoch: 2, iter: 2200/6250, total_iter: 14701
  [Train] loss: 0.1134, score: 0.9375
epoch: 2, iter: 2300/6250, total_iter: 14801
  [Train] loss: 0.1800, score: 0.9375
epoch: 2, iter: 2400/6250, total_iter: 14901
  [Train] loss: 0.2383, score: 0.8750

[Evaluation at iteration 15000]
  [Dev] loss: 0.2325, score: 0.9352
  🎉 Best accuracy updated: 0.93440 --> 0.93520
epoch: 2, iter: 2500/6250, total_iter: 15001
  [Train] loss: 0.3905, score: 0.8750
epoch: 2, iter: 2600/6250, total_iter: 15101
  [Train] loss: 0.3170, score: 0.9375
epoch: 2, iter: 2700/6250, total_iter: 15201
  [Train] loss: 0.0511, score: 1.0000
epoch: 2, iter: 2800/6250, total_iter: 15301
  [Train] loss: 0.3360, score: 0.9375
epoch: 2, iter: 2900/6250, total_iter: 15401
  [Train] loss: 0.1413, score: 0.9375

[Evaluation at iteration 15500]
  [Dev] loss: 0.2311, score: 0.9345
epoch: 2, iter: 3000/6250, total_iter: 15501
  [Train] loss: 0.3107, score: 0.8750
epoch: 2, iter: 3100/6250, total_iter: 15601
  [Train] loss: 0.4948, score: 0.8750
epoch: 2, iter: 3200/6250, total_iter: 15701
  [Train] loss: 0.2383, score: 0.9375
epoch: 2, iter: 3300/6250, total_iter: 15801
  [Train] loss: 0.2170, score: 0.9375
epoch: 2, iter: 3400/6250, total_iter: 15901
  [Train] loss: 0.2372, score: 0.9375

[Evaluation at iteration 16000]
  [Dev] loss: 0.2313, score: 0.9352
epoch: 2, iter: 3500/6250, total_iter: 16001
  [Train] loss: 0.0367, score: 1.0000
epoch: 2, iter: 3600/6250, total_iter: 16101
  [Train] loss: 0.1476, score: 0.9375
epoch: 2, iter: 3700/6250, total_iter: 16201
  [Train] loss: 0.2130, score: 0.9375
epoch: 2, iter: 3800/6250, total_iter: 16301
  [Train] loss: 0.1911, score: 0.9375
epoch: 2, iter: 3900/6250, total_iter: 16401
  [Train] loss: 0.2336, score: 0.9375

[Evaluation at iteration 16500]
  [Dev] loss: 0.2292, score: 0.9356
  🎉 Best accuracy updated: 0.93520 --> 0.93560
epoch: 2, iter: 4000/6250, total_iter: 16501
  [Train] loss: 0.1606, score: 0.9375
epoch: 2, iter: 4100/6250, total_iter: 16601
  [Train] loss: 0.0388, score: 1.0000
epoch: 2, iter: 4200/6250, total_iter: 16701
  [Train] loss: 0.1327, score: 0.9375
epoch: 2, iter: 4300/6250, total_iter: 16801
  [Train] loss: 0.0780, score: 1.0000
epoch: 2, iter: 4400/6250, total_iter: 16901
  [Train] loss: 0.0802, score: 0.9375

[Evaluation at iteration 17000]
  [Dev] loss: 0.2285, score: 0.9365
  🎉 Best accuracy updated: 0.93560 --> 0.93650
epoch: 2, iter: 4500/6250, total_iter: 17001
  [Train] loss: 0.5929, score: 0.6875
epoch: 2, iter: 4600/6250, total_iter: 17101
  [Train] loss: 1.0303, score: 0.8125
epoch: 2, iter: 4700/6250, total_iter: 17201
  [Train] loss: 0.6460, score: 0.8750
epoch: 2, iter: 4800/6250, total_iter: 17301
  [Train] loss: 0.2381, score: 0.9375
epoch: 2, iter: 4900/6250, total_iter: 17401
  [Train] loss: 0.1764, score: 0.9375

[Evaluation at iteration 17500]
  [Dev] loss: 0.2281, score: 0.9362
epoch: 2, iter: 5000/6250, total_iter: 17501
  [Train] loss: 0.1782, score: 0.9375
epoch: 2, iter: 5100/6250, total_iter: 17601
  [Train] loss: 0.3509, score: 0.9375
epoch: 2, iter: 5200/6250, total_iter: 17701
  [Train] loss: 0.7022, score: 0.8125
epoch: 2, iter: 5300/6250, total_iter: 17801
  [Train] loss: 0.2960, score: 0.9375
epoch: 2, iter: 5400/6250, total_iter: 17901
  [Train] loss: 0.2736, score: 0.9375

[Evaluation at iteration 18000]
  [Dev] loss: 0.2275, score: 0.9353
epoch: 2, iter: 5500/6250, total_iter: 18001
  [Train] loss: 0.1826, score: 0.9375
epoch: 2, iter: 5600/6250, total_iter: 18101
  [Train] loss: 0.0909, score: 1.0000
epoch: 2, iter: 5700/6250, total_iter: 18201
  [Train] loss: 0.2771, score: 0.9375
epoch: 2, iter: 5800/6250, total_iter: 18301
  [Train] loss: 0.1882, score: 0.8750
epoch: 2, iter: 5900/6250, total_iter: 18401
  [Train] loss: 0.2363, score: 0.8750

[Evaluation at iteration 18500]
  [Dev] loss: 0.2267, score: 0.9362
epoch: 2, iter: 6000/6250, total_iter: 18501
  [Train] loss: 0.6455, score: 0.8125
epoch: 2, iter: 6100/6250, total_iter: 18601
  [Train] loss: 0.3215, score: 0.8750
epoch: 2, iter: 6200/6250, total_iter: 18701
  [Train] loss: 1.0771, score: 0.8125
epoch: 3, iter: 0/6250, total_iter: 18751
  [Train] loss: 0.1991, score: 0.9375
epoch: 3, iter: 100/6250, total_iter: 18851
  [Train] loss: 0.2422, score: 0.9375
epoch: 3, iter: 200/6250, total_iter: 18951
  [Train] loss: 0.1307, score: 0.9375

[Evaluation at iteration 19000]
  [Dev] loss: 0.2255, score: 0.9360
epoch: 3, iter: 300/6250, total_iter: 19051
  [Train] loss: 0.5023, score: 0.8125
epoch: 3, iter: 400/6250, total_iter: 19151
  [Train] loss: 0.4694, score: 0.9375
epoch: 3, iter: 500/6250, total_iter: 19251
  [Train] loss: 0.1366, score: 0.9375
epoch: 3, iter: 600/6250, total_iter: 19351
  [Train] loss: 0.0823, score: 1.0000
epoch: 3, iter: 700/6250, total_iter: 19451
  [Train] loss: 0.1052, score: 1.0000

[Evaluation at iteration 19500]
  [Dev] loss: 0.2246, score: 0.9368
  🎉 Best accuracy updated: 0.93650 --> 0.93680
epoch: 3, iter: 800/6250, total_iter: 19551
  [Train] loss: 1.1162, score: 0.8750
epoch: 3, iter: 900/6250, total_iter: 19651
  [Train] loss: 0.0743, score: 1.0000
epoch: 3, iter: 1000/6250, total_iter: 19751
  [Train] loss: 0.1943, score: 0.9375
epoch: 3, iter: 1100/6250, total_iter: 19851
  [Train] loss: 0.4388, score: 0.8125
epoch: 3, iter: 1200/6250, total_iter: 19951
  [Train] loss: 0.3729, score: 0.8125

[Evaluation at iteration 20000]
  [Dev] loss: 0.2236, score: 0.9372
  🎉 Best accuracy updated: 0.93680 --> 0.93720
epoch: 3, iter: 1300/6250, total_iter: 20051
  [Train] loss: 0.5710, score: 0.7500
epoch: 3, iter: 1400/6250, total_iter: 20151
  [Train] loss: 0.2240, score: 0.9375
epoch: 3, iter: 1500/6250, total_iter: 20251
  [Train] loss: 0.0274, score: 1.0000
epoch: 3, iter: 1600/6250, total_iter: 20351
  [Train] loss: 0.5834, score: 0.8125
epoch: 3, iter: 1700/6250, total_iter: 20451
  [Train] loss: 0.1316, score: 0.9375

[Evaluation at iteration 20500]
  [Dev] loss: 0.2233, score: 0.9363
epoch: 3, iter: 1800/6250, total_iter: 20551
  [Train] loss: 0.1990, score: 0.9375
epoch: 3, iter: 1900/6250, total_iter: 20651
  [Train] loss: 0.2314, score: 0.8750
epoch: 3, iter: 2000/6250, total_iter: 20751
  [Train] loss: 0.5264, score: 0.8125
epoch: 3, iter: 2100/6250, total_iter: 20851
  [Train] loss: 0.9389, score: 0.9375
epoch: 3, iter: 2200/6250, total_iter: 20951
  [Train] loss: 0.2764, score: 0.8750

[Evaluation at iteration 21000]
  [Dev] loss: 0.2226, score: 0.9382
  🎉 Best accuracy updated: 0.93720 --> 0.93820
epoch: 3, iter: 2300/6250, total_iter: 21051
  [Train] loss: 0.4207, score: 0.8125
epoch: 3, iter: 2400/6250, total_iter: 21151
  [Train] loss: 0.0616, score: 1.0000
epoch: 3, iter: 2500/6250, total_iter: 21251
  [Train] loss: 0.1910, score: 0.9375
epoch: 3, iter: 2600/6250, total_iter: 21351
  [Train] loss: 0.3059, score: 0.8750
epoch: 3, iter: 2700/6250, total_iter: 21451
  [Train] loss: 0.4135, score: 0.8750

[Evaluation at iteration 21500]
  [Dev] loss: 0.2216, score: 0.9388
  🎉 Best accuracy updated: 0.93820 --> 0.93880
epoch: 3, iter: 2800/6250, total_iter: 21551
  [Train] loss: 0.4732, score: 0.9375
epoch: 3, iter: 2900/6250, total_iter: 21651
  [Train] loss: 0.2766, score: 0.8750
epoch: 3, iter: 3000/6250, total_iter: 21751
  [Train] loss: 0.3899, score: 0.8750
epoch: 3, iter: 3100/6250, total_iter: 21851
  [Train] loss: 0.1484, score: 1.0000
epoch: 3, iter: 3200/6250, total_iter: 21951
  [Train] loss: 0.6076, score: 0.8125

[Evaluation at iteration 22000]
  [Dev] loss: 0.2222, score: 0.9380
epoch: 3, iter: 3300/6250, total_iter: 22051
  [Train] loss: 0.4497, score: 0.9375
epoch: 3, iter: 3400/6250, total_iter: 22151
  [Train] loss: 0.1978, score: 0.8750
epoch: 3, iter: 3500/6250, total_iter: 22251
  [Train] loss: 0.0822, score: 1.0000
epoch: 3, iter: 3600/6250, total_iter: 22351
  [Train] loss: 0.1499, score: 1.0000
epoch: 3, iter: 3700/6250, total_iter: 22451
  [Train] loss: 0.3529, score: 0.8750

[Evaluation at iteration 22500]
  [Dev] loss: 0.2205, score: 0.9383
epoch: 3, iter: 3800/6250, total_iter: 22551
  [Train] loss: 0.2950, score: 0.8750
epoch: 3, iter: 3900/6250, total_iter: 22651
  [Train] loss: 0.2664, score: 0.8125
epoch: 3, iter: 4000/6250, total_iter: 22751
  [Train] loss: 0.2442, score: 0.9375
epoch: 3, iter: 4100/6250, total_iter: 22851
  [Train] loss: 0.1269, score: 0.9375
epoch: 3, iter: 4200/6250, total_iter: 22951
  [Train] loss: 0.1260, score: 0.9375

[Evaluation at iteration 23000]
  [Dev] loss: 0.2205, score: 0.9377
epoch: 3, iter: 4300/6250, total_iter: 23051
  [Train] loss: 0.2423, score: 0.8750
epoch: 3, iter: 4400/6250, total_iter: 23151
  [Train] loss: 0.7299, score: 0.8125
epoch: 3, iter: 4500/6250, total_iter: 23251
  [Train] loss: 0.2056, score: 0.9375
epoch: 3, iter: 4600/6250, total_iter: 23351
  [Train] loss: 0.0356, score: 1.0000
epoch: 3, iter: 4700/6250, total_iter: 23451
  [Train] loss: 0.0710, score: 1.0000

[Evaluation at iteration 23500]
  [Dev] loss: 0.2193, score: 0.9390
  🎉 Best accuracy updated: 0.93880 --> 0.93900
epoch: 3, iter: 4800/6250, total_iter: 23551
  [Train] loss: 0.1851, score: 0.9375
epoch: 3, iter: 4900/6250, total_iter: 23651
  [Train] loss: 0.1054, score: 1.0000
epoch: 3, iter: 5000/6250, total_iter: 23751
  [Train] loss: 0.2484, score: 0.8750
epoch: 3, iter: 5100/6250, total_iter: 23851
  [Train] loss: 0.1239, score: 1.0000
epoch: 3, iter: 5200/6250, total_iter: 23951
  [Train] loss: 0.8643, score: 0.8750

[Evaluation at iteration 24000]
  [Dev] loss: 0.2192, score: 0.9384
epoch: 3, iter: 5300/6250, total_iter: 24051
  [Train] loss: 0.3764, score: 0.8750
epoch: 3, iter: 5400/6250, total_iter: 24151
  [Train] loss: 0.2125, score: 0.9375
epoch: 3, iter: 5500/6250, total_iter: 24251
  [Train] loss: 0.2866, score: 0.9375
epoch: 3, iter: 5600/6250, total_iter: 24351
  [Train] loss: 0.1502, score: 0.8750
epoch: 3, iter: 5700/6250, total_iter: 24451
  [Train] loss: 0.2458, score: 0.9375

[Evaluation at iteration 24500]
  [Dev] loss: 0.2182, score: 0.9386
epoch: 3, iter: 5800/6250, total_iter: 24551
  [Train] loss: 0.4316, score: 0.8750
epoch: 3, iter: 5900/6250, total_iter: 24651
  [Train] loss: 0.1479, score: 0.9375
epoch: 3, iter: 6000/6250, total_iter: 24751
  [Train] loss: 0.0552, score: 1.0000
epoch: 3, iter: 6100/6250, total_iter: 24851
  [Train] loss: 0.2065, score: 0.9375
epoch: 3, iter: 6200/6250, total_iter: 24951
  [Train] loss: 0.1332, score: 0.9375

[Evaluation at iteration 25000]
  [Dev] loss: 0.2193, score: 0.9382
epoch: 4, iter: 0/6250, total_iter: 25001
  [Train] loss: 0.0877, score: 1.0000
epoch: 4, iter: 100/6250, total_iter: 25101
  [Train] loss: 0.1195, score: 0.9375
epoch: 4, iter: 200/6250, total_iter: 25201
  [Train] loss: 0.2409, score: 0.8750
epoch: 4, iter: 300/6250, total_iter: 25301
  [Train] loss: 0.1594, score: 0.9375
epoch: 4, iter: 400/6250, total_iter: 25401
  [Train] loss: 0.3148, score: 0.8750

[Evaluation at iteration 25500]
  [Dev] loss: 0.2173, score: 0.9387
epoch: 4, iter: 500/6250, total_iter: 25501
  [Train] loss: 0.1448, score: 0.9375
epoch: 4, iter: 600/6250, total_iter: 25601
  [Train] loss: 0.1295, score: 1.0000
epoch: 4, iter: 700/6250, total_iter: 25701
  [Train] loss: 0.1106, score: 0.9375
epoch: 4, iter: 800/6250, total_iter: 25801
  [Train] loss: 0.4570, score: 0.8750
epoch: 4, iter: 900/6250, total_iter: 25901
  [Train] loss: 0.1786, score: 1.0000

[Evaluation at iteration 26000]
  [Dev] loss: 0.2161, score: 0.9378
epoch: 4, iter: 1000/6250, total_iter: 26001
  [Train] loss: 0.0856, score: 1.0000
epoch: 4, iter: 1100/6250, total_iter: 26101
  [Train] loss: 0.1815, score: 0.9375
epoch: 4, iter: 1200/6250, total_iter: 26201
  [Train] loss: 0.0453, score: 1.0000
epoch: 4, iter: 1300/6250, total_iter: 26301
  [Train] loss: 0.1033, score: 1.0000
epoch: 4, iter: 1400/6250, total_iter: 26401
  [Train] loss: 0.2060, score: 0.9375

[Evaluation at iteration 26500]
  [Dev] loss: 0.2160, score: 0.9402
  🎉 Best accuracy updated: 0.93900 --> 0.94020
epoch: 4, iter: 1500/6250, total_iter: 26501
  [Train] loss: 0.0478, score: 1.0000
epoch: 4, iter: 1600/6250, total_iter: 26601
  [Train] loss: 0.1851, score: 0.9375
epoch: 4, iter: 1700/6250, total_iter: 26701
  [Train] loss: 0.3974, score: 0.8125
epoch: 4, iter: 1800/6250, total_iter: 26801
  [Train] loss: 0.0609, score: 1.0000
epoch: 4, iter: 1900/6250, total_iter: 26901
  [Train] loss: 0.0925, score: 1.0000

[Evaluation at iteration 27000]
  [Dev] loss: 0.2154, score: 0.9407
  🎉 Best accuracy updated: 0.94020 --> 0.94070
epoch: 4, iter: 2000/6250, total_iter: 27001
  [Train] loss: 0.1981, score: 0.9375
epoch: 4, iter: 2100/6250, total_iter: 27101
  [Train] loss: 0.3107, score: 0.9375
epoch: 4, iter: 2200/6250, total_iter: 27201
  [Train] loss: 0.1229, score: 0.9375
epoch: 4, iter: 2300/6250, total_iter: 27301
  [Train] loss: 0.5302, score: 0.9375
epoch: 4, iter: 2400/6250, total_iter: 27401
  [Train] loss: 0.4451, score: 0.8125

[Evaluation at iteration 27500]
  [Dev] loss: 0.2142, score: 0.9403
epoch: 4, iter: 2500/6250, total_iter: 27501
  [Train] loss: 0.1810, score: 0.9375
epoch: 4, iter: 2600/6250, total_iter: 27601
  [Train] loss: 0.0639, score: 1.0000
epoch: 4, iter: 2700/6250, total_iter: 27701
  [Train] loss: 0.3151, score: 0.9375
epoch: 4, iter: 2800/6250, total_iter: 27801
  [Train] loss: 0.1469, score: 0.9375
epoch: 4, iter: 2900/6250, total_iter: 27901
  [Train] loss: 0.0154, score: 1.0000

[Evaluation at iteration 28000]
  [Dev] loss: 0.2130, score: 0.9399
epoch: 4, iter: 3000/6250, total_iter: 28001
  [Train] loss: 0.1570, score: 0.9375
epoch: 4, iter: 3100/6250, total_iter: 28101
  [Train] loss: 0.4367, score: 0.9375
epoch: 4, iter: 3200/6250, total_iter: 28201
  [Train] loss: 0.0502, score: 1.0000
epoch: 4, iter: 3300/6250, total_iter: 28301
  [Train] loss: 0.1225, score: 0.9375
epoch: 4, iter: 3400/6250, total_iter: 28401
  [Train] loss: 0.3134, score: 0.9375

[Evaluation at iteration 28500]
  [Dev] loss: 0.2138, score: 0.9396
epoch: 4, iter: 3500/6250, total_iter: 28501
  [Train] loss: 0.5996, score: 0.8750
epoch: 4, iter: 3600/6250, total_iter: 28601
  [Train] loss: 0.1210, score: 0.9375
epoch: 4, iter: 3700/6250, total_iter: 28701
  [Train] loss: 0.0578, score: 1.0000
epoch: 4, iter: 3800/6250, total_iter: 28801
  [Train] loss: 0.3411, score: 0.8750
epoch: 4, iter: 3900/6250, total_iter: 28901
  [Train] loss: 0.0374, score: 1.0000

[Evaluation at iteration 29000]
  [Dev] loss: 0.2117, score: 0.9402
epoch: 4, iter: 4000/6250, total_iter: 29001
  [Train] loss: 0.0525, score: 1.0000
epoch: 4, iter: 4100/6250, total_iter: 29101
  [Train] loss: 0.5255, score: 0.8750
epoch: 4, iter: 4200/6250, total_iter: 29201
  [Train] loss: 0.1371, score: 0.9375
epoch: 4, iter: 4300/6250, total_iter: 29301
  [Train] loss: 0.5854, score: 0.8125
epoch: 4, iter: 4400/6250, total_iter: 29401
  [Train] loss: 0.2240, score: 0.8750

[Evaluation at iteration 29500]
  [Dev] loss: 0.2123, score: 0.9403
epoch: 4, iter: 4500/6250, total_iter: 29501
  [Train] loss: 0.0371, score: 1.0000
epoch: 4, iter: 4600/6250, total_iter: 29601
  [Train] loss: 0.0242, score: 1.0000
epoch: 4, iter: 4700/6250, total_iter: 29701
  [Train] loss: 0.1822, score: 0.9375
epoch: 4, iter: 4800/6250, total_iter: 29801
  [Train] loss: 0.1275, score: 1.0000
epoch: 4, iter: 4900/6250, total_iter: 29901
  [Train] loss: 0.3417, score: 0.9375

[Evaluation at iteration 30000]
  [Dev] loss: 0.2108, score: 0.9413
  🎉 Best accuracy updated: 0.94070 --> 0.94130
epoch: 4, iter: 5000/6250, total_iter: 30001
  [Train] loss: 0.1600, score: 0.9375
epoch: 4, iter: 5100/6250, total_iter: 30101
  [Train] loss: 0.0408, score: 1.0000
epoch: 4, iter: 5200/6250, total_iter: 30201
  [Train] loss: 0.3122, score: 0.9375
epoch: 4, iter: 5300/6250, total_iter: 30301
  [Train] loss: 0.0981, score: 1.0000
epoch: 4, iter: 5400/6250, total_iter: 30401
  [Train] loss: 0.1618, score: 0.9375

[Evaluation at iteration 30500]
  [Dev] loss: 0.2107, score: 0.9415
  🎉 Best accuracy updated: 0.94130 --> 0.94150
epoch: 4, iter: 5500/6250, total_iter: 30501
  [Train] loss: 0.4930, score: 0.8750
epoch: 4, iter: 5600/6250, total_iter: 30601
  [Train] loss: 0.4149, score: 0.8750
epoch: 4, iter: 5700/6250, total_iter: 30701
  [Train] loss: 0.3238, score: 0.8750
epoch: 4, iter: 5800/6250, total_iter: 30801
  [Train] loss: 0.2660, score: 0.8750
epoch: 4, iter: 5900/6250, total_iter: 30901
  [Train] loss: 0.1413, score: 0.9375

[Evaluation at iteration 31000]
  [Dev] loss: 0.2101, score: 0.9394
epoch: 4, iter: 6000/6250, total_iter: 31001
  [Train] loss: 0.5365, score: 0.8750
epoch: 4, iter: 6100/6250, total_iter: 31101
  [Train] loss: 0.0928, score: 1.0000
epoch: 4, iter: 6200/6250, total_iter: 31201
  [Train] loss: 0.1552, score: 0.8750

==================================================
Training completed! Best validation accuracy: 0.9415
==================================================
Best validation accuracy with rotation augmentation: 0.9415
```


## MultiStepLR, combinedCNN
```
PS C:\Users\吴羽茜\Desktop\Project1-2026\PJ1\codes> python train_combined.py
Creating augmented dataset with combined transformation (translate + rotate)...
Original training samples: 50000
Augmented training samples: 100000
epoch: 0, iter: 0/6250, total_iter: 1
  [Train] loss: 2.3021, score: 0.1250
epoch: 0, iter: 100/6250, total_iter: 101
  [Train] loss: 2.3071, score: 0.0000
epoch: 0, iter: 200/6250, total_iter: 201
  [Train] loss: 2.2950, score: 0.4375
epoch: 0, iter: 300/6250, total_iter: 301
  [Train] loss: 2.2840, score: 0.5000
epoch: 0, iter: 400/6250, total_iter: 401
  [Train] loss: 2.2857, score: 0.1250

[Evaluation at iteration 500]
  [Dev] loss: 2.2598, score: 0.3575
  🎉 Best accuracy updated: 0.00000 --> 0.35750
epoch: 0, iter: 500/6250, total_iter: 501
  [Train] loss: 2.2835, score: 0.1250
epoch: 0, iter: 600/6250, total_iter: 601
  [Train] loss: 2.2383, score: 0.3125
epoch: 0, iter: 700/6250, total_iter: 701
  [Train] loss: 2.2196, score: 0.3750
epoch: 0, iter: 800/6250, total_iter: 801
  [Train] loss: 2.1282, score: 0.3750
epoch: 0, iter: 900/6250, total_iter: 901
  [Train] loss: 2.0850, score: 0.4375

[Evaluation at iteration 1000]
  [Dev] loss: 1.5248, score: 0.7147
  🎉 Best accuracy updated: 0.35750 --> 0.71470
epoch: 0, iter: 1000/6250, total_iter: 1001
  [Train] loss: 1.6025, score: 0.5000
epoch: 0, iter: 1100/6250, total_iter: 1101
  [Train] loss: 1.1796, score: 0.6875
epoch: 0, iter: 1200/6250, total_iter: 1201
  [Train] loss: 0.9626, score: 0.8125
epoch: 0, iter: 1300/6250, total_iter: 1301
  [Train] loss: 0.5968, score: 0.8750
epoch: 0, iter: 1400/6250, total_iter: 1401
  [Train] loss: 1.3498, score: 0.6875

[Evaluation at iteration 1500]
  [Dev] loss: 0.6020, score: 0.8411
  🎉 Best accuracy updated: 0.71470 --> 0.84110
epoch: 0, iter: 1500/6250, total_iter: 1501
  [Train] loss: 0.5360, score: 0.8750
epoch: 0, iter: 1600/6250, total_iter: 1601
  [Train] loss: 1.0779, score: 0.5625
epoch: 0, iter: 1700/6250, total_iter: 1701
  [Train] loss: 0.5334, score: 0.8750
epoch: 0, iter: 1800/6250, total_iter: 1801
  [Train] loss: 0.3978, score: 0.8750
epoch: 0, iter: 1900/6250, total_iter: 1901
  [Train] loss: 0.6883, score: 0.7500

[Evaluation at iteration 2000]
  [Dev] loss: 0.4698, score: 0.8712
  🎉 Best accuracy updated: 0.84110 --> 0.87120
epoch: 0, iter: 2000/6250, total_iter: 2001
  [Train] loss: 0.6369, score: 0.8125
epoch: 0, iter: 2100/6250, total_iter: 2101
  [Train] loss: 0.8766, score: 0.6875
epoch: 0, iter: 2200/6250, total_iter: 2201
  [Train] loss: 0.6729, score: 0.7500
epoch: 0, iter: 2300/6250, total_iter: 2301
  [Train] loss: 0.6017, score: 0.7500
epoch: 0, iter: 2400/6250, total_iter: 2401
  [Train] loss: 1.2008, score: 0.6250

[Evaluation at iteration 2500]
  [Dev] loss: 0.4169, score: 0.8900
  🎉 Best accuracy updated: 0.87120 --> 0.89000
epoch: 0, iter: 2500/6250, total_iter: 2501
  [Train] loss: 0.4741, score: 0.8750
epoch: 0, iter: 2600/6250, total_iter: 2601
  [Train] loss: 0.7398, score: 0.7500
epoch: 0, iter: 2700/6250, total_iter: 2701
  [Train] loss: 0.8647, score: 0.6875
epoch: 0, iter: 2800/6250, total_iter: 2801
  [Train] loss: 0.6020, score: 0.7500
epoch: 0, iter: 2900/6250, total_iter: 2901
  [Train] loss: 0.5489, score: 0.8125

[Evaluation at iteration 3000]
  [Dev] loss: 0.3826, score: 0.8975
  🎉 Best accuracy updated: 0.89000 --> 0.89750
epoch: 0, iter: 3000/6250, total_iter: 3001
  [Train] loss: 0.5977, score: 0.7500
epoch: 0, iter: 3100/6250, total_iter: 3101
  [Train] loss: 0.4250, score: 0.8750
epoch: 0, iter: 3200/6250, total_iter: 3201
  [Train] loss: 0.4363, score: 0.8750
epoch: 0, iter: 3300/6250, total_iter: 3301
  [Train] loss: 0.5481, score: 0.7500
epoch: 0, iter: 3400/6250, total_iter: 3401
  [Train] loss: 0.5526, score: 0.8125

[Evaluation at iteration 3500]
  [Dev] loss: 0.3502, score: 0.9039
  🎉 Best accuracy updated: 0.89750 --> 0.90390
epoch: 0, iter: 3500/6250, total_iter: 3501
  [Train] loss: 0.3473, score: 0.9375
epoch: 0, iter: 3600/6250, total_iter: 3601
  [Train] loss: 0.4650, score: 0.8125
epoch: 0, iter: 3700/6250, total_iter: 3701
  [Train] loss: 0.5591, score: 0.7500
epoch: 0, iter: 3800/6250, total_iter: 3801
  [Train] loss: 0.2507, score: 0.9375
epoch: 0, iter: 3900/6250, total_iter: 3901
  [Train] loss: 0.5061, score: 0.8125

[Evaluation at iteration 4000]
  [Dev] loss: 0.3312, score: 0.9103
  🎉 Best accuracy updated: 0.90390 --> 0.91030
epoch: 0, iter: 4000/6250, total_iter: 4001
  [Train] loss: 0.7329, score: 0.7500
epoch: 0, iter: 4100/6250, total_iter: 4101
  [Train] loss: 0.6796, score: 0.8125
epoch: 0, iter: 4200/6250, total_iter: 4201
  [Train] loss: 0.4685, score: 1.0000
epoch: 0, iter: 4300/6250, total_iter: 4301
  [Train] loss: 0.2795, score: 0.9375
epoch: 0, iter: 4400/6250, total_iter: 4401
  [Train] loss: 0.4792, score: 0.8750

[Evaluation at iteration 4500]
  [Dev] loss: 0.3162, score: 0.9132
  🎉 Best accuracy updated: 0.91030 --> 0.91320
epoch: 0, iter: 4500/6250, total_iter: 4501
  [Train] loss: 0.3455, score: 0.9375
epoch: 0, iter: 4600/6250, total_iter: 4601
  [Train] loss: 0.3092, score: 0.9375
epoch: 0, iter: 4700/6250, total_iter: 4701
  [Train] loss: 0.3406, score: 0.9375
epoch: 0, iter: 4800/6250, total_iter: 4801
  [Train] loss: 0.4800, score: 0.9375
epoch: 0, iter: 4900/6250, total_iter: 4901
  [Train] loss: 0.4884, score: 0.8750

[Evaluation at iteration 5000]
  [Dev] loss: 0.2975, score: 0.9223
  🎉 Best accuracy updated: 0.91320 --> 0.92230
epoch: 0, iter: 5000/6250, total_iter: 5001
  [Train] loss: 0.3957, score: 0.8750
epoch: 0, iter: 5100/6250, total_iter: 5101
  [Train] loss: 0.5072, score: 0.8125
epoch: 0, iter: 5200/6250, total_iter: 5201
  [Train] loss: 0.5079, score: 0.7500
epoch: 0, iter: 5300/6250, total_iter: 5301
  [Train] loss: 0.7556, score: 0.7500
epoch: 0, iter: 5400/6250, total_iter: 5401
  [Train] loss: 0.5923, score: 0.7500

[Evaluation at iteration 5500]
  [Dev] loss: 0.2878, score: 0.9232
  🎉 Best accuracy updated: 0.92230 --> 0.92320
epoch: 0, iter: 5500/6250, total_iter: 5501
  [Train] loss: 0.5532, score: 0.8750
epoch: 0, iter: 5600/6250, total_iter: 5601
  [Train] loss: 1.1108, score: 0.8125
epoch: 0, iter: 5700/6250, total_iter: 5701
  [Train] loss: 0.2125, score: 1.0000
epoch: 0, iter: 5800/6250, total_iter: 5801
  [Train] loss: 0.4786, score: 0.8750
epoch: 0, iter: 5900/6250, total_iter: 5901
  [Train] loss: 0.4903, score: 0.8750

[Evaluation at iteration 6000]
  [Dev] loss: 0.2636, score: 0.9311
  🎉 Best accuracy updated: 0.92320 --> 0.93110
epoch: 0, iter: 6000/6250, total_iter: 6001
  [Train] loss: 0.2872, score: 0.8750
epoch: 0, iter: 6100/6250, total_iter: 6101
  [Train] loss: 0.2911, score: 0.9375
epoch: 0, iter: 6200/6250, total_iter: 6201
  [Train] loss: 0.7628, score: 0.8125
epoch: 1, iter: 0/6250, total_iter: 6251
  [Train] loss: 0.5969, score: 0.8750
epoch: 1, iter: 100/6250, total_iter: 6351
  [Train] loss: 0.3646, score: 0.8750
epoch: 1, iter: 200/6250, total_iter: 6451
  [Train] loss: 0.8247, score: 0.7500

[Evaluation at iteration 6500]
  [Dev] loss: 0.2503, score: 0.9337
  🎉 Best accuracy updated: 0.93110 --> 0.93370
epoch: 1, iter: 300/6250, total_iter: 6551
  [Train] loss: 0.4521, score: 0.8125
epoch: 1, iter: 400/6250, total_iter: 6651
  [Train] loss: 0.1755, score: 1.0000
epoch: 1, iter: 500/6250, total_iter: 6751
  [Train] loss: 0.2732, score: 0.8125
epoch: 1, iter: 600/6250, total_iter: 6851
  [Train] loss: 0.6805, score: 0.8125
epoch: 1, iter: 700/6250, total_iter: 6951
  [Train] loss: 0.3437, score: 0.9375

[Evaluation at iteration 7000]
  [Dev] loss: 0.2477, score: 0.9333
epoch: 1, iter: 800/6250, total_iter: 7051
  [Train] loss: 0.5607, score: 0.8750
epoch: 1, iter: 900/6250, total_iter: 7151
  [Train] loss: 0.1868, score: 0.9375
epoch: 1, iter: 1000/6250, total_iter: 7251
  [Train] loss: 0.2965, score: 0.8750
epoch: 1, iter: 1100/6250, total_iter: 7351
  [Train] loss: 0.5537, score: 0.8750
epoch: 1, iter: 1200/6250, total_iter: 7451
  [Train] loss: 0.1255, score: 1.0000

[Evaluation at iteration 7500]
  [Dev] loss: 0.2415, score: 0.9358
  🎉 Best accuracy updated: 0.93370 --> 0.93580
epoch: 1, iter: 1300/6250, total_iter: 7551
  [Train] loss: 0.1198, score: 1.0000
epoch: 1, iter: 1400/6250, total_iter: 7651
  [Train] loss: 0.7146, score: 0.8750
epoch: 1, iter: 1500/6250, total_iter: 7751
  [Train] loss: 0.4637, score: 0.8750
epoch: 1, iter: 1600/6250, total_iter: 7851
  [Train] loss: 0.2474, score: 0.9375
epoch: 1, iter: 1700/6250, total_iter: 7951
  [Train] loss: 0.6045, score: 0.8750

[Evaluation at iteration 8000]
  [Dev] loss: 0.2313, score: 0.9387
  🎉 Best accuracy updated: 0.93580 --> 0.93870
epoch: 1, iter: 1800/6250, total_iter: 8051
  [Train] loss: 0.4752, score: 0.8750
epoch: 1, iter: 1900/6250, total_iter: 8151
  [Train] loss: 0.3085, score: 0.9375
epoch: 1, iter: 2000/6250, total_iter: 8251
  [Train] loss: 0.3537, score: 0.8750
epoch: 1, iter: 2100/6250, total_iter: 8351
  [Train] loss: 0.3736, score: 0.7500
epoch: 1, iter: 2200/6250, total_iter: 8451
  [Train] loss: 0.7040, score: 0.8125

[Evaluation at iteration 8500]
  [Dev] loss: 0.2249, score: 0.9419
  🎉 Best accuracy updated: 0.93870 --> 0.94190
epoch: 1, iter: 2300/6250, total_iter: 8551
  [Train] loss: 0.0924, score: 1.0000
epoch: 1, iter: 2400/6250, total_iter: 8651
  [Train] loss: 0.3418, score: 0.9375
epoch: 1, iter: 2500/6250, total_iter: 8751
  [Train] loss: 0.2156, score: 0.9375
epoch: 1, iter: 2600/6250, total_iter: 8851
  [Train] loss: 0.3106, score: 0.8750
epoch: 1, iter: 2700/6250, total_iter: 8951
  [Train] loss: 0.2381, score: 0.9375

[Evaluation at iteration 9000]
  [Dev] loss: 0.2210, score: 0.9414
epoch: 1, iter: 2800/6250, total_iter: 9051
  [Train] loss: 0.1156, score: 1.0000
epoch: 1, iter: 2900/6250, total_iter: 9151
  [Train] loss: 0.3913, score: 0.8750
epoch: 1, iter: 3000/6250, total_iter: 9251
  [Train] loss: 0.4537, score: 0.8750
epoch: 1, iter: 3100/6250, total_iter: 9351
  [Train] loss: 0.3486, score: 0.9375
epoch: 1, iter: 3200/6250, total_iter: 9451
  [Train] loss: 0.1781, score: 1.0000

[Evaluation at iteration 9500]
  [Dev] loss: 0.2159, score: 0.9445
  🎉 Best accuracy updated: 0.94190 --> 0.94450
epoch: 1, iter: 3300/6250, total_iter: 9551
  [Train] loss: 0.2673, score: 0.9375
epoch: 1, iter: 3400/6250, total_iter: 9651
  [Train] loss: 0.8117, score: 0.8125
epoch: 1, iter: 3500/6250, total_iter: 9751
  [Train] loss: 0.2897, score: 0.9375
epoch: 1, iter: 3600/6250, total_iter: 9851
  [Train] loss: 0.5172, score: 0.9375
epoch: 1, iter: 3700/6250, total_iter: 9951
  [Train] loss: 0.3680, score: 0.9375

[Evaluation at iteration 10000]
  [Dev] loss: 0.2140, score: 0.9423
epoch: 1, iter: 3800/6250, total_iter: 10051
  [Train] loss: 0.3517, score: 0.8750
epoch: 1, iter: 3900/6250, total_iter: 10151
  [Train] loss: 0.1800, score: 0.9375
epoch: 1, iter: 4000/6250, total_iter: 10251
  [Train] loss: 0.3634, score: 0.9375
epoch: 1, iter: 4100/6250, total_iter: 10351
  [Train] loss: 0.2955, score: 0.8750
epoch: 1, iter: 4200/6250, total_iter: 10451
  [Train] loss: 0.5280, score: 0.9375

[Evaluation at iteration 10500]
  [Dev] loss: 0.2117, score: 0.9446
  🎉 Best accuracy updated: 0.94450 --> 0.94460
epoch: 1, iter: 4300/6250, total_iter: 10551
  [Train] loss: 0.4009, score: 0.9375
epoch: 1, iter: 4400/6250, total_iter: 10651
  [Train] loss: 0.2907, score: 0.9375
epoch: 1, iter: 4500/6250, total_iter: 10751
  [Train] loss: 0.4008, score: 0.8750
epoch: 1, iter: 4600/6250, total_iter: 10851
  [Train] loss: 0.2014, score: 0.9375
epoch: 1, iter: 4700/6250, total_iter: 10951
  [Train] loss: 0.2099, score: 0.8750

[Evaluation at iteration 11000]
  [Dev] loss: 0.2074, score: 0.9461
  🎉 Best accuracy updated: 0.94460 --> 0.94610
epoch: 1, iter: 4800/6250, total_iter: 11051
  [Train] loss: 0.1667, score: 1.0000
epoch: 1, iter: 4900/6250, total_iter: 11151
  [Train] loss: 0.2095, score: 0.9375
epoch: 1, iter: 5000/6250, total_iter: 11251
  [Train] loss: 0.7594, score: 0.8750
epoch: 1, iter: 5100/6250, total_iter: 11351
  [Train] loss: 0.3482, score: 0.8750
epoch: 1, iter: 5200/6250, total_iter: 11451
  [Train] loss: 0.1607, score: 1.0000

[Evaluation at iteration 11500]
  [Dev] loss: 0.2039, score: 0.9465
  🎉 Best accuracy updated: 0.94610 --> 0.94650
epoch: 1, iter: 5300/6250, total_iter: 11551
  [Train] loss: 0.2958, score: 0.9375
epoch: 1, iter: 5400/6250, total_iter: 11651
  [Train] loss: 0.1935, score: 0.9375
epoch: 1, iter: 5500/6250, total_iter: 11751
  [Train] loss: 0.5360, score: 0.8750
epoch: 1, iter: 5600/6250, total_iter: 11851
  [Train] loss: 0.2790, score: 0.9375
epoch: 1, iter: 5700/6250, total_iter: 11951
  [Train] loss: 0.4014, score: 0.9375

[Evaluation at iteration 12000]
  [Dev] loss: 0.2013, score: 0.9466
  🎉 Best accuracy updated: 0.94650 --> 0.94660
epoch: 1, iter: 5800/6250, total_iter: 12051
  [Train] loss: 0.4336, score: 0.8750
epoch: 1, iter: 5900/6250, total_iter: 12151
  [Train] loss: 0.0981, score: 1.0000
epoch: 1, iter: 6000/6250, total_iter: 12251
  [Train] loss: 0.3119, score: 0.9375
epoch: 1, iter: 6100/6250, total_iter: 12351
  [Train] loss: 0.3772, score: 0.9375
epoch: 1, iter: 6200/6250, total_iter: 12451
  [Train] loss: 0.2764, score: 0.9375

[Evaluation at iteration 12500]
  [Dev] loss: 0.2014, score: 0.9453
epoch: 2, iter: 0/6250, total_iter: 12501
  [Train] loss: 0.4536, score: 0.8750
epoch: 2, iter: 100/6250, total_iter: 12601
  [Train] loss: 0.0695, score: 1.0000
epoch: 2, iter: 200/6250, total_iter: 12701
  [Train] loss: 0.3464, score: 0.8750
epoch: 2, iter: 300/6250, total_iter: 12801
  [Train] loss: 0.5427, score: 0.9375
epoch: 2, iter: 400/6250, total_iter: 12901
  [Train] loss: 0.4423, score: 0.8125

[Evaluation at iteration 13000]
  [Dev] loss: 0.1990, score: 0.9478
  🎉 Best accuracy updated: 0.94660 --> 0.94780
epoch: 2, iter: 500/6250, total_iter: 13001
  [Train] loss: 0.0560, score: 1.0000
epoch: 2, iter: 600/6250, total_iter: 13101
  [Train] loss: 0.7168, score: 0.7500
epoch: 2, iter: 700/6250, total_iter: 13201
  [Train] loss: 0.4609, score: 0.7500
epoch: 2, iter: 800/6250, total_iter: 13301
  [Train] loss: 0.2103, score: 1.0000
epoch: 2, iter: 900/6250, total_iter: 13401
  [Train] loss: 0.4727, score: 0.8125

[Evaluation at iteration 13500]
  [Dev] loss: 0.1981, score: 0.9470
epoch: 2, iter: 1000/6250, total_iter: 13501
  [Train] loss: 0.2323, score: 1.0000
epoch: 2, iter: 1100/6250, total_iter: 13601
  [Train] loss: 0.1788, score: 1.0000
epoch: 2, iter: 1200/6250, total_iter: 13701
  [Train] loss: 0.3964, score: 0.8750
epoch: 2, iter: 1300/6250, total_iter: 13801
  [Train] loss: 0.2771, score: 0.9375
epoch: 2, iter: 1400/6250, total_iter: 13901
  [Train] loss: 0.2700, score: 1.0000

[Evaluation at iteration 14000]
  [Dev] loss: 0.1961, score: 0.9493
  🎉 Best accuracy updated: 0.94780 --> 0.94930
epoch: 2, iter: 1500/6250, total_iter: 14001
  [Train] loss: 0.3300, score: 0.8750
epoch: 2, iter: 1600/6250, total_iter: 14101
  [Train] loss: 0.3016, score: 0.8750
epoch: 2, iter: 1700/6250, total_iter: 14201
  [Train] loss: 0.3322, score: 0.9375
epoch: 2, iter: 1800/6250, total_iter: 14301
  [Train] loss: 0.2544, score: 0.9375
epoch: 2, iter: 1900/6250, total_iter: 14401
  [Train] loss: 0.2303, score: 0.9375

[Evaluation at iteration 14500]
  [Dev] loss: 0.1956, score: 0.9469
epoch: 2, iter: 2000/6250, total_iter: 14501
  [Train] loss: 0.2046, score: 0.9375
epoch: 2, iter: 2100/6250, total_iter: 14601
  [Train] loss: 0.1149, score: 1.0000
epoch: 2, iter: 2200/6250, total_iter: 14701
  [Train] loss: 0.2405, score: 0.8750
epoch: 2, iter: 2300/6250, total_iter: 14801
  [Train] loss: 0.4445, score: 0.7500
epoch: 2, iter: 2400/6250, total_iter: 14901
  [Train] loss: 0.2392, score: 0.9375

[Evaluation at iteration 15000]
  [Dev] loss: 0.1944, score: 0.9483
epoch: 2, iter: 2500/6250, total_iter: 15001
  [Train] loss: 0.1116, score: 1.0000
epoch: 2, iter: 2600/6250, total_iter: 15101
  [Train] loss: 0.1481, score: 0.9375
epoch: 2, iter: 2700/6250, total_iter: 15201
  [Train] loss: 0.1149, score: 1.0000
epoch: 2, iter: 2800/6250, total_iter: 15301
  [Train] loss: 0.1025, score: 1.0000
epoch: 2, iter: 2900/6250, total_iter: 15401
  [Train] loss: 0.4489, score: 0.9375

[Evaluation at iteration 15500]
  [Dev] loss: 0.1922, score: 0.9498
  🎉 Best accuracy updated: 0.94930 --> 0.94980
epoch: 2, iter: 3000/6250, total_iter: 15501
  [Train] loss: 0.0876, score: 1.0000
epoch: 2, iter: 3100/6250, total_iter: 15601
  [Train] loss: 0.1159, score: 1.0000
epoch: 2, iter: 3200/6250, total_iter: 15701
  [Train] loss: 0.5655, score: 0.8125
epoch: 2, iter: 3300/6250, total_iter: 15801
  [Train] loss: 0.1552, score: 0.9375
epoch: 2, iter: 3400/6250, total_iter: 15901
  [Train] loss: 0.1649, score: 1.0000

[Evaluation at iteration 16000]
  [Dev] loss: 0.1924, score: 0.9505
  🎉 Best accuracy updated: 0.94980 --> 0.95050
epoch: 2, iter: 3500/6250, total_iter: 16001
  [Train] loss: 0.1749, score: 0.8750
epoch: 2, iter: 3600/6250, total_iter: 16101
  [Train] loss: 0.1081, score: 1.0000
epoch: 2, iter: 3700/6250, total_iter: 16201
  [Train] loss: 0.3429, score: 0.9375
epoch: 2, iter: 3800/6250, total_iter: 16301
  [Train] loss: 0.3300, score: 0.8750
epoch: 2, iter: 3900/6250, total_iter: 16401
  [Train] loss: 0.1650, score: 1.0000

[Evaluation at iteration 16500]
  [Dev] loss: 0.1917, score: 0.9506
  🎉 Best accuracy updated: 0.95050 --> 0.95060
epoch: 2, iter: 4000/6250, total_iter: 16501
  [Train] loss: 0.2357, score: 1.0000
epoch: 2, iter: 4100/6250, total_iter: 16601
  [Train] loss: 0.4311, score: 0.8750
epoch: 2, iter: 4200/6250, total_iter: 16701
  [Train] loss: 0.7283, score: 0.7500
epoch: 2, iter: 4300/6250, total_iter: 16801
  [Train] loss: 0.4015, score: 0.8750
epoch: 2, iter: 4400/6250, total_iter: 16901
  [Train] loss: 0.3340, score: 0.8750

[Evaluation at iteration 17000]
  [Dev] loss: 0.1900, score: 0.9489
epoch: 2, iter: 4500/6250, total_iter: 17001
  [Train] loss: 0.1508, score: 0.9375
epoch: 2, iter: 4600/6250, total_iter: 17101
  [Train] loss: 0.1130, score: 1.0000
epoch: 2, iter: 4700/6250, total_iter: 17201
  [Train] loss: 0.1316, score: 1.0000
epoch: 2, iter: 4800/6250, total_iter: 17301
  [Train] loss: 0.2897, score: 0.9375
epoch: 2, iter: 4900/6250, total_iter: 17401
  [Train] loss: 0.1410, score: 0.9375

[Evaluation at iteration 17500]
  [Dev] loss: 0.1886, score: 0.9495
epoch: 2, iter: 5000/6250, total_iter: 17501
  [Train] loss: 0.2502, score: 0.9375
epoch: 2, iter: 5100/6250, total_iter: 17601
  [Train] loss: 0.1750, score: 1.0000
epoch: 2, iter: 5200/6250, total_iter: 17701
  [Train] loss: 0.6853, score: 0.8750
epoch: 2, iter: 5300/6250, total_iter: 17801
  [Train] loss: 0.1393, score: 1.0000
epoch: 2, iter: 5400/6250, total_iter: 17901
  [Train] loss: 0.4518, score: 0.9375

[Evaluation at iteration 18000]
  [Dev] loss: 0.1870, score: 0.9505
epoch: 2, iter: 5500/6250, total_iter: 18001
  [Train] loss: 0.3262, score: 0.8750
epoch: 2, iter: 5600/6250, total_iter: 18101
  [Train] loss: 0.3862, score: 0.8750
epoch: 2, iter: 5700/6250, total_iter: 18201
  [Train] loss: 0.1158, score: 1.0000
epoch: 2, iter: 5800/6250, total_iter: 18301
  [Train] loss: 0.1377, score: 1.0000
epoch: 2, iter: 5900/6250, total_iter: 18401
  [Train] loss: 1.0183, score: 0.6875

[Evaluation at iteration 18500]
  [Dev] loss: 0.1874, score: 0.9502
epoch: 2, iter: 6000/6250, total_iter: 18501
  [Train] loss: 0.3352, score: 0.9375
epoch: 2, iter: 6100/6250, total_iter: 18601
  [Train] loss: 0.3755, score: 0.9375
epoch: 2, iter: 6200/6250, total_iter: 18701
  [Train] loss: 0.2003, score: 0.9375
epoch: 3, iter: 0/6250, total_iter: 18751
  [Train] loss: 0.2047, score: 0.9375
epoch: 3, iter: 100/6250, total_iter: 18851
  [Train] loss: 0.4024, score: 0.8125
epoch: 3, iter: 200/6250, total_iter: 18951
  [Train] loss: 0.3925, score: 0.8750

[Evaluation at iteration 19000]
  [Dev] loss: 0.1859, score: 0.9505
epoch: 3, iter: 300/6250, total_iter: 19051
  [Train] loss: 0.2675, score: 0.8750
epoch: 3, iter: 400/6250, total_iter: 19151
  [Train] loss: 0.3997, score: 0.9375
epoch: 3, iter: 500/6250, total_iter: 19251
  [Train] loss: 0.1985, score: 0.9375
epoch: 3, iter: 600/6250, total_iter: 19351
  [Train] loss: 0.4555, score: 0.8750
epoch: 3, iter: 700/6250, total_iter: 19451
  [Train] loss: 0.4510, score: 0.8750

[Evaluation at iteration 19500]
  [Dev] loss: 0.1848, score: 0.9507
  🎉 Best accuracy updated: 0.95060 --> 0.95070
epoch: 3, iter: 800/6250, total_iter: 19551
  [Train] loss: 0.2535, score: 0.8750
epoch: 3, iter: 900/6250, total_iter: 19651
  [Train] loss: 0.0288, score: 1.0000
epoch: 3, iter: 1000/6250, total_iter: 19751
  [Train] loss: 0.0847, score: 1.0000
epoch: 3, iter: 1100/6250, total_iter: 19851
  [Train] loss: 0.1560, score: 1.0000
epoch: 3, iter: 1200/6250, total_iter: 19951
  [Train] loss: 0.3617, score: 0.8125

[Evaluation at iteration 20000]
  [Dev] loss: 0.1847, score: 0.9504
epoch: 3, iter: 1300/6250, total_iter: 20051
  [Train] loss: 0.3217, score: 0.8750
epoch: 3, iter: 1400/6250, total_iter: 20151
  [Train] loss: 0.1754, score: 0.9375
epoch: 3, iter: 1500/6250, total_iter: 20251
  [Train] loss: 0.3772, score: 0.8125
epoch: 3, iter: 1600/6250, total_iter: 20351
  [Train] loss: 0.2386, score: 0.8750
epoch: 3, iter: 1700/6250, total_iter: 20451
  [Train] loss: 0.3388, score: 0.8750

[Evaluation at iteration 20500]
  [Dev] loss: 0.1830, score: 0.9515
  🎉 Best accuracy updated: 0.95070 --> 0.95150
epoch: 3, iter: 1800/6250, total_iter: 20551
  [Train] loss: 0.3949, score: 0.9375
epoch: 3, iter: 1900/6250, total_iter: 20651
  [Train] loss: 0.2068, score: 1.0000
epoch: 3, iter: 2000/6250, total_iter: 20751
  [Train] loss: 0.1308, score: 1.0000
epoch: 3, iter: 2100/6250, total_iter: 20851
  [Train] loss: 0.0817, score: 1.0000
epoch: 3, iter: 2200/6250, total_iter: 20951
  [Train] loss: 0.4471, score: 0.8750

[Evaluation at iteration 21000]
  [Dev] loss: 0.1818, score: 0.9528
  🎉 Best accuracy updated: 0.95150 --> 0.95280
epoch: 3, iter: 2300/6250, total_iter: 21051
  [Train] loss: 0.1606, score: 1.0000
epoch: 3, iter: 2400/6250, total_iter: 21151
  [Train] loss: 0.1677, score: 0.9375
epoch: 3, iter: 2500/6250, total_iter: 21251
  [Train] loss: 0.1315, score: 0.9375
epoch: 3, iter: 2600/6250, total_iter: 21351
  [Train] loss: 0.1372, score: 0.9375
epoch: 3, iter: 2700/6250, total_iter: 21451
  [Train] loss: 0.2520, score: 0.9375

[Evaluation at iteration 21500]
  [Dev] loss: 0.1806, score: 0.9518
epoch: 3, iter: 2800/6250, total_iter: 21551
  [Train] loss: 0.5234, score: 0.7500
epoch: 3, iter: 2900/6250, total_iter: 21651
  [Train] loss: 0.1678, score: 1.0000
epoch: 3, iter: 3000/6250, total_iter: 21751
  [Train] loss: 0.3063, score: 0.8750
epoch: 3, iter: 3100/6250, total_iter: 21851
  [Train] loss: 0.1749, score: 0.9375
epoch: 3, iter: 3200/6250, total_iter: 21951
  [Train] loss: 0.2123, score: 0.9375

[Evaluation at iteration 22000]
  [Dev] loss: 0.1806, score: 0.9508
epoch: 3, iter: 3300/6250, total_iter: 22051
  [Train] loss: 0.2225, score: 0.9375
epoch: 3, iter: 3400/6250, total_iter: 22151
  [Train] loss: 0.2099, score: 0.9375
epoch: 3, iter: 3500/6250, total_iter: 22251
  [Train] loss: 0.4116, score: 0.7500
epoch: 3, iter: 3600/6250, total_iter: 22351
  [Train] loss: 0.3467, score: 0.8125
epoch: 3, iter: 3700/6250, total_iter: 22451
  [Train] loss: 0.1868, score: 0.9375

[Evaluation at iteration 22500]
  [Dev] loss: 0.1799, score: 0.9522
epoch: 3, iter: 3800/6250, total_iter: 22551
  [Train] loss: 0.3862, score: 0.9375
epoch: 3, iter: 3900/6250, total_iter: 22651
  [Train] loss: 0.1428, score: 1.0000
epoch: 3, iter: 4000/6250, total_iter: 22751
  [Train] loss: 0.1825, score: 1.0000
epoch: 3, iter: 4100/6250, total_iter: 22851
  [Train] loss: 0.5600, score: 0.8750
epoch: 3, iter: 4200/6250, total_iter: 22951
  [Train] loss: 0.2205, score: 0.9375

[Evaluation at iteration 23000]
  [Dev] loss: 0.1792, score: 0.9528
epoch: 3, iter: 4300/6250, total_iter: 23051
  [Train] loss: 0.2809, score: 0.9375
epoch: 3, iter: 4400/6250, total_iter: 23151
  [Train] loss: 0.5531, score: 0.8750
epoch: 3, iter: 4500/6250, total_iter: 23251
  [Train] loss: 0.4559, score: 0.8750
epoch: 3, iter: 4600/6250, total_iter: 23351
  [Train] loss: 0.3006, score: 0.8750
epoch: 3, iter: 4700/6250, total_iter: 23451
  [Train] loss: 0.1594, score: 1.0000

[Evaluation at iteration 23500]
  [Dev] loss: 0.1771, score: 0.9523
epoch: 3, iter: 4800/6250, total_iter: 23551
  [Train] loss: 0.5135, score: 0.8750
epoch: 3, iter: 4900/6250, total_iter: 23651
  [Train] loss: 0.2453, score: 0.8750
epoch: 3, iter: 5000/6250, total_iter: 23751
  [Train] loss: 0.1056, score: 1.0000
epoch: 3, iter: 5100/6250, total_iter: 23851
  [Train] loss: 0.4838, score: 0.8750
epoch: 3, iter: 5200/6250, total_iter: 23951
  [Train] loss: 0.0841, score: 1.0000

[Evaluation at iteration 24000]
  [Dev] loss: 0.1760, score: 0.9528
epoch: 3, iter: 5300/6250, total_iter: 24051
  [Train] loss: 0.2780, score: 0.9375
epoch: 3, iter: 5400/6250, total_iter: 24151
  [Train] loss: 0.6776, score: 0.8750
epoch: 3, iter: 5500/6250, total_iter: 24251
  [Train] loss: 0.1046, score: 1.0000
epoch: 3, iter: 5600/6250, total_iter: 24351
  [Train] loss: 0.1060, score: 1.0000
epoch: 3, iter: 5700/6250, total_iter: 24451
  [Train] loss: 0.1458, score: 0.9375

[Evaluation at iteration 24500]
  [Dev] loss: 0.1758, score: 0.9529
  🎉 Best accuracy updated: 0.95280 --> 0.95290
epoch: 3, iter: 5800/6250, total_iter: 24551
  [Train] loss: 0.1195, score: 1.0000
epoch: 3, iter: 5900/6250, total_iter: 24651
  [Train] loss: 0.2737, score: 0.9375
epoch: 3, iter: 6000/6250, total_iter: 24751
  [Train] loss: 0.2403, score: 0.9375
epoch: 3, iter: 6100/6250, total_iter: 24851
  [Train] loss: 0.4019, score: 0.8750
epoch: 3, iter: 6200/6250, total_iter: 24951
  [Train] loss: 0.1208, score: 0.9375

[Evaluation at iteration 25000]
  [Dev] loss: 0.1748, score: 0.9537
  🎉 Best accuracy updated: 0.95290 --> 0.95370
epoch: 4, iter: 0/6250, total_iter: 25001
  [Train] loss: 0.1640, score: 0.9375
epoch: 4, iter: 100/6250, total_iter: 25101
  [Train] loss: 0.1244, score: 1.0000
epoch: 4, iter: 200/6250, total_iter: 25201
  [Train] loss: 0.2064, score: 0.8750
epoch: 4, iter: 300/6250, total_iter: 25301
  [Train] loss: 0.5830, score: 0.9375
epoch: 4, iter: 400/6250, total_iter: 25401
  [Train] loss: 0.5206, score: 0.8125

[Evaluation at iteration 25500]
  [Dev] loss: 0.1730, score: 0.9540
  🎉 Best accuracy updated: 0.95370 --> 0.95400
epoch: 4, iter: 500/6250, total_iter: 25501
  [Train] loss: 0.2368, score: 0.9375
epoch: 4, iter: 600/6250, total_iter: 25601
  [Train] loss: 0.2860, score: 0.8125
epoch: 4, iter: 700/6250, total_iter: 25701
  [Train] loss: 0.3126, score: 0.9375
epoch: 4, iter: 800/6250, total_iter: 25801
  [Train] loss: 0.1995, score: 0.9375
epoch: 4, iter: 900/6250, total_iter: 25901
  [Train] loss: 0.2926, score: 0.9375

[Evaluation at iteration 26000]
  [Dev] loss: 0.1738, score: 0.9528
epoch: 4, iter: 1000/6250, total_iter: 26001
  [Train] loss: 0.1844, score: 1.0000
epoch: 4, iter: 1100/6250, total_iter: 26101
  [Train] loss: 0.4174, score: 0.8750
epoch: 4, iter: 1200/6250, total_iter: 26201
  [Train] loss: 0.4362, score: 0.8125
epoch: 4, iter: 1300/6250, total_iter: 26301
  [Train] loss: 0.4166, score: 0.8750
epoch: 4, iter: 1400/6250, total_iter: 26401
  [Train] loss: 0.1932, score: 1.0000

[Evaluation at iteration 26500]
  [Dev] loss: 0.1723, score: 0.9533
epoch: 4, iter: 1500/6250, total_iter: 26501
  [Train] loss: 0.1988, score: 1.0000
epoch: 4, iter: 1600/6250, total_iter: 26601
  [Train] loss: 0.2708, score: 0.9375
epoch: 4, iter: 1700/6250, total_iter: 26701
  [Train] loss: 0.6587, score: 0.7500
epoch: 4, iter: 1800/6250, total_iter: 26801
  [Train] loss: 0.2508, score: 0.9375
epoch: 4, iter: 1900/6250, total_iter: 26901
  [Train] loss: 0.3961, score: 0.9375

[Evaluation at iteration 27000]
  [Dev] loss: 0.1718, score: 0.9544
  🎉 Best accuracy updated: 0.95400 --> 0.95440
epoch: 4, iter: 2000/6250, total_iter: 27001
  [Train] loss: 0.1585, score: 0.9375
epoch: 4, iter: 2100/6250, total_iter: 27101
  [Train] loss: 0.4099, score: 0.8125
epoch: 4, iter: 2200/6250, total_iter: 27201
  [Train] loss: 0.2737, score: 0.8750
epoch: 4, iter: 2300/6250, total_iter: 27301
  [Train] loss: 0.6075, score: 0.8750
epoch: 4, iter: 2400/6250, total_iter: 27401
  [Train] loss: 0.2465, score: 0.9375

[Evaluation at iteration 27500]
  [Dev] loss: 0.1719, score: 0.9540
epoch: 4, iter: 2500/6250, total_iter: 27501
  [Train] loss: 0.1230, score: 1.0000
epoch: 4, iter: 2600/6250, total_iter: 27601
  [Train] loss: 0.1857, score: 0.9375
epoch: 4, iter: 2700/6250, total_iter: 27701
  [Train] loss: 0.1612, score: 0.9375
epoch: 4, iter: 2800/6250, total_iter: 27801
  [Train] loss: 0.7103, score: 0.7500
epoch: 4, iter: 2900/6250, total_iter: 27901
  [Train] loss: 0.0595, score: 1.0000

[Evaluation at iteration 28000]
  [Dev] loss: 0.1697, score: 0.9543
epoch: 4, iter: 3000/6250, total_iter: 28001
  [Train] loss: 0.0776, score: 1.0000
epoch: 4, iter: 3100/6250, total_iter: 28101
  [Train] loss: 0.6010, score: 0.8750
epoch: 4, iter: 3200/6250, total_iter: 28201
  [Train] loss: 0.1901, score: 0.9375
epoch: 4, iter: 3300/6250, total_iter: 28301
  [Train] loss: 0.2959, score: 0.8750
epoch: 4, iter: 3400/6250, total_iter: 28401
  [Train] loss: 0.2470, score: 0.8750

[Evaluation at iteration 28500]
  [Dev] loss: 0.1696, score: 0.9535
epoch: 4, iter: 3500/6250, total_iter: 28501
  [Train] loss: 0.4676, score: 0.8125
epoch: 4, iter: 3600/6250, total_iter: 28601
  [Train] loss: 0.8651, score: 0.8125
epoch: 4, iter: 3700/6250, total_iter: 28701
  [Train] loss: 0.1141, score: 1.0000
epoch: 4, iter: 3800/6250, total_iter: 28801
  [Train] loss: 0.0994, score: 0.9375
epoch: 4, iter: 3900/6250, total_iter: 28901
  [Train] loss: 0.2219, score: 0.9375

[Evaluation at iteration 29000]
  [Dev] loss: 0.1678, score: 0.9545
  🎉 Best accuracy updated: 0.95440 --> 0.95450
epoch: 4, iter: 4000/6250, total_iter: 29001
  [Train] loss: 0.1315, score: 1.0000
epoch: 4, iter: 4100/6250, total_iter: 29101
  [Train] loss: 0.1328, score: 1.0000
epoch: 4, iter: 4200/6250, total_iter: 29201
  [Train] loss: 0.6416, score: 0.7500
epoch: 4, iter: 4300/6250, total_iter: 29301
  [Train] loss: 0.3346, score: 0.8750
epoch: 4, iter: 4400/6250, total_iter: 29401
  [Train] loss: 0.0315, score: 1.0000

[Evaluation at iteration 29500]
  [Dev] loss: 0.1675, score: 0.9549
  🎉 Best accuracy updated: 0.95450 --> 0.95490
epoch: 4, iter: 4500/6250, total_iter: 29501
  [Train] loss: 0.1256, score: 0.9375
epoch: 4, iter: 4600/6250, total_iter: 29601
  [Train] loss: 0.2685, score: 0.9375
epoch: 4, iter: 4700/6250, total_iter: 29701
  [Train] loss: 0.1356, score: 1.0000
epoch: 4, iter: 4800/6250, total_iter: 29801
  [Train] loss: 0.4041, score: 0.8125
epoch: 4, iter: 4900/6250, total_iter: 29901
  [Train] loss: 0.2881, score: 0.9375

[Evaluation at iteration 30000]
  [Dev] loss: 0.1663, score: 0.9553
  🎉 Best accuracy updated: 0.95490 --> 0.95530
epoch: 4, iter: 5000/6250, total_iter: 30001
  [Train] loss: 0.5705, score: 0.8125
epoch: 4, iter: 5100/6250, total_iter: 30101
  [Train] loss: 0.0593, score: 1.0000
epoch: 4, iter: 5200/6250, total_iter: 30201
  [Train] loss: 0.3362, score: 0.9375
epoch: 4, iter: 5300/6250, total_iter: 30301
  [Train] loss: 0.3041, score: 0.8750
epoch: 4, iter: 5400/6250, total_iter: 30401
  [Train] loss: 0.1784, score: 0.9375

[Evaluation at iteration 30500]
  [Dev] loss: 0.1659, score: 0.9558
  🎉 Best accuracy updated: 0.95530 --> 0.95580
epoch: 4, iter: 5500/6250, total_iter: 30501
  [Train] loss: 0.2554, score: 0.8750
epoch: 4, iter: 5600/6250, total_iter: 30601
  [Train] loss: 0.1474, score: 1.0000
epoch: 4, iter: 5700/6250, total_iter: 30701
  [Train] loss: 0.5668, score: 0.8125
epoch: 4, iter: 5800/6250, total_iter: 30801
  [Train] loss: 0.3821, score: 0.8125
epoch: 4, iter: 5900/6250, total_iter: 30901
  [Train] loss: 0.2301, score: 0.9375

[Evaluation at iteration 31000]
  [Dev] loss: 0.1653, score: 0.9555
epoch: 4, iter: 6000/6250, total_iter: 31001
  [Train] loss: 0.3379, score: 0.9375
epoch: 4, iter: 6100/6250, total_iter: 31101
  [Train] loss: 0.2585, score: 0.9375
epoch: 4, iter: 6200/6250, total_iter: 31201
  [Train] loss: 0.6993, score: 0.6875

==================================================
Training completed! Best validation accuracy: 0.9558
==================================================
Best validation accuracy with combined augmentation: 0.9558
```


## None, pureCNN
```
PS C:\Users\吴羽茜\Desktop\Project1-2026\PJ1\codes> python test_train.py
epoch: 0, iter: 0/3125, total_iter: 1
  [Train] loss: 2.2991, score: 0.2500
epoch: 0, iter: 100/3125, total_iter: 101
  [Train] loss: 2.2975, score: 0.1875
epoch: 0, iter: 200/3125, total_iter: 201
  [Train] loss: 2.2756, score: 0.3750
epoch: 0, iter: 300/3125, total_iter: 301
  [Train] loss: 2.2538, score: 0.3750
epoch: 0, iter: 400/3125, total_iter: 401
  [Train] loss: 2.1888, score: 0.2500

[Evaluation at iteration 500]
  [Dev] loss: 2.0632, score: 0.4050
  🎉 Best accuracy updated: 0.00000 --> 0.40500
epoch: 0, iter: 500/3125, total_iter: 501
  [Train] loss: 2.0652, score: 0.5000
epoch: 0, iter: 600/3125, total_iter: 601
  [Train] loss: 1.7752, score: 0.6250
epoch: 0, iter: 700/3125, total_iter: 701
  [Train] loss: 1.4156, score: 0.8125
epoch: 0, iter: 800/3125, total_iter: 801
  [Train] loss: 0.9313, score: 0.6875
epoch: 0, iter: 900/3125, total_iter: 901
  [Train] loss: 0.6257, score: 0.8125

[Evaluation at iteration 1000]
  [Dev] loss: 0.6361, score: 0.8378
  🎉 Best accuracy updated: 0.40500 --> 0.83780
epoch: 0, iter: 1000/3125, total_iter: 1001
  [Train] loss: 0.9130, score: 0.6875
epoch: 0, iter: 1100/3125, total_iter: 1101
  [Train] loss: 0.5235, score: 0.8750
epoch: 0, iter: 1200/3125, total_iter: 1201
  [Train] loss: 0.4783, score: 0.8750
epoch: 0, iter: 1300/3125, total_iter: 1301
  [Train] loss: 0.7021, score: 0.7500
epoch: 0, iter: 1400/3125, total_iter: 1401
  [Train] loss: 0.4472, score: 0.8125

[Evaluation at iteration 1500]
  [Dev] loss: 0.4480, score: 0.8733
  🎉 Best accuracy updated: 0.83780 --> 0.87330
epoch: 0, iter: 1500/3125, total_iter: 1501
  [Train] loss: 0.7326, score: 0.8125
epoch: 0, iter: 1600/3125, total_iter: 1601
  [Train] loss: 0.2581, score: 1.0000
epoch: 0, iter: 1700/3125, total_iter: 1701
  [Train] loss: 0.7815, score: 0.7500
epoch: 0, iter: 1800/3125, total_iter: 1801
  [Train] loss: 0.4071, score: 0.9375
epoch: 0, iter: 1900/3125, total_iter: 1901
  [Train] loss: 0.3963, score: 0.9375

[Evaluation at iteration 2000]
  [Dev] loss: 0.3765, score: 0.8950
  🎉 Best accuracy updated: 0.87330 --> 0.89500
epoch: 0, iter: 2000/3125, total_iter: 2001
  [Train] loss: 0.3777, score: 0.8125
epoch: 0, iter: 2100/3125, total_iter: 2101
  [Train] loss: 0.4226, score: 0.8125
epoch: 0, iter: 2200/3125, total_iter: 2201
  [Train] loss: 0.1078, score: 0.9375
epoch: 0, iter: 2300/3125, total_iter: 2301
  [Train] loss: 0.2740, score: 0.8750
epoch: 0, iter: 2400/3125, total_iter: 2401
  [Train] loss: 0.2361, score: 0.9375

[Evaluation at iteration 2500]
  [Dev] loss: 0.3536, score: 0.8983
  🎉 Best accuracy updated: 0.89500 --> 0.89830
epoch: 0, iter: 2500/3125, total_iter: 2501
  [Train] loss: 0.9457, score: 0.8125
epoch: 0, iter: 2600/3125, total_iter: 2601
  [Train] loss: 0.1082, score: 1.0000
epoch: 0, iter: 2700/3125, total_iter: 2701
  [Train] loss: 0.1194, score: 1.0000
epoch: 0, iter: 2800/3125, total_iter: 2801
  [Train] loss: 0.2215, score: 0.9375
epoch: 0, iter: 2900/3125, total_iter: 2901
  [Train] loss: 0.0888, score: 1.0000

[Evaluation at iteration 3000]
  [Dev] loss: 0.3336, score: 0.9053
  🎉 Best accuracy updated: 0.89830 --> 0.90530
epoch: 0, iter: 3000/3125, total_iter: 3001
  [Train] loss: 0.1307, score: 1.0000
epoch: 0, iter: 3100/3125, total_iter: 3101
  [Train] loss: 0.1898, score: 0.8750
epoch: 1, iter: 0/3125, total_iter: 3126
  [Train] loss: 0.1375, score: 0.9375
epoch: 1, iter: 100/3125, total_iter: 3226
  [Train] loss: 0.2563, score: 0.9375
epoch: 1, iter: 200/3125, total_iter: 3326
  [Train] loss: 0.0896, score: 1.0000
epoch: 1, iter: 300/3125, total_iter: 3426
  [Train] loss: 0.2238, score: 0.8750

[Evaluation at iteration 3500]
  [Dev] loss: 0.3258, score: 0.9068
  🎉 Best accuracy updated: 0.90530 --> 0.90680
epoch: 1, iter: 400/3125, total_iter: 3526
  [Train] loss: 0.7776, score: 0.7500
epoch: 1, iter: 500/3125, total_iter: 3626
  [Train] loss: 0.2178, score: 0.9375
epoch: 1, iter: 600/3125, total_iter: 3726
  [Train] loss: 0.0732, score: 1.0000
epoch: 1, iter: 700/3125, total_iter: 3826
  [Train] loss: 0.0785, score: 1.0000
epoch: 1, iter: 800/3125, total_iter: 3926
  [Train] loss: 0.3370, score: 0.8125

[Evaluation at iteration 4000]
  [Dev] loss: 0.2977, score: 0.9126
  🎉 Best accuracy updated: 0.90680 --> 0.91260
epoch: 1, iter: 900/3125, total_iter: 4026
  [Train] loss: 0.1276, score: 0.9375
epoch: 1, iter: 1000/3125, total_iter: 4126
  [Train] loss: 0.1932, score: 0.9375
epoch: 1, iter: 1100/3125, total_iter: 4226
  [Train] loss: 0.0471, score: 1.0000
epoch: 1, iter: 1200/3125, total_iter: 4326
  [Train] loss: 0.0461, score: 1.0000
epoch: 1, iter: 1300/3125, total_iter: 4426
  [Train] loss: 0.4246, score: 0.8750

[Evaluation at iteration 4500]
  [Dev] loss: 0.2898, score: 0.9168
  🎉 Best accuracy updated: 0.91260 --> 0.91680
epoch: 1, iter: 1400/3125, total_iter: 4526
  [Train] loss: 0.1847, score: 0.9375
epoch: 1, iter: 1500/3125, total_iter: 4626
  [Train] loss: 0.5972, score: 0.8125
epoch: 1, iter: 1600/3125, total_iter: 4726
  [Train] loss: 0.3007, score: 0.8750
epoch: 1, iter: 1700/3125, total_iter: 4826
  [Train] loss: 0.0489, score: 1.0000
epoch: 1, iter: 1800/3125, total_iter: 4926
  [Train] loss: 0.2255, score: 0.8750

[Evaluation at iteration 5000]
  [Dev] loss: 0.2705, score: 0.9250
  🎉 Best accuracy updated: 0.91680 --> 0.92500
epoch: 1, iter: 1900/3125, total_iter: 5026
  [Train] loss: 0.3687, score: 0.8750
epoch: 1, iter: 2000/3125, total_iter: 5126
  [Train] loss: 0.1951, score: 0.9375
epoch: 1, iter: 2100/3125, total_iter: 5226
  [Train] loss: 0.1577, score: 0.9375
epoch: 1, iter: 2200/3125, total_iter: 5326
  [Train] loss: 0.1933, score: 1.0000
epoch: 1, iter: 2300/3125, total_iter: 5426
  [Train] loss: 0.3823, score: 0.9375

[Evaluation at iteration 5500]
  [Dev] loss: 0.2556, score: 0.9263
  🎉 Best accuracy updated: 0.92500 --> 0.92630
epoch: 1, iter: 2400/3125, total_iter: 5526
  [Train] loss: 0.6933, score: 0.8125
epoch: 1, iter: 2500/3125, total_iter: 5626
  [Train] loss: 0.0962, score: 0.9375
epoch: 1, iter: 2600/3125, total_iter: 5726
  [Train] loss: 0.0504, score: 1.0000
epoch: 1, iter: 2700/3125, total_iter: 5826
  [Train] loss: 0.1359, score: 0.9375
epoch: 1, iter: 2800/3125, total_iter: 5926
  [Train] loss: 0.0228, score: 1.0000

[Evaluation at iteration 6000]
  [Dev] loss: 0.2460, score: 0.9269
  🎉 Best accuracy updated: 0.92630 --> 0.92690
epoch: 1, iter: 2900/3125, total_iter: 6026
  [Train] loss: 0.2570, score: 0.8750
epoch: 1, iter: 3000/3125, total_iter: 6126
  [Train] loss: 0.2828, score: 0.8750
epoch: 1, iter: 3100/3125, total_iter: 6226
  [Train] loss: 0.1344, score: 0.9375
epoch: 2, iter: 0/3125, total_iter: 6251
  [Train] loss: 0.6604, score: 0.9375
epoch: 2, iter: 100/3125, total_iter: 6351
  [Train] loss: 0.1795, score: 0.9375
epoch: 2, iter: 200/3125, total_iter: 6451
  [Train] loss: 0.0635, score: 1.0000

[Evaluation at iteration 6500]
  [Dev] loss: 0.2316, score: 0.9347
  🎉 Best accuracy updated: 0.92690 --> 0.93470
epoch: 2, iter: 300/3125, total_iter: 6551
  [Train] loss: 0.0420, score: 1.0000
epoch: 2, iter: 400/3125, total_iter: 6651
  [Train] loss: 0.1738, score: 0.9375
epoch: 2, iter: 500/3125, total_iter: 6751
  [Train] loss: 0.3861, score: 0.8125
epoch: 2, iter: 600/3125, total_iter: 6851
  [Train] loss: 0.2559, score: 0.9375
epoch: 2, iter: 700/3125, total_iter: 6951
  [Train] loss: 0.3605, score: 0.8125

[Evaluation at iteration 7000]
  [Dev] loss: 0.2293, score: 0.9366
  🎉 Best accuracy updated: 0.93470 --> 0.93660
epoch: 2, iter: 800/3125, total_iter: 7051
  [Train] loss: 0.1225, score: 0.9375
epoch: 2, iter: 900/3125, total_iter: 7151
  [Train] loss: 0.3179, score: 0.8750
epoch: 2, iter: 1000/3125, total_iter: 7251
  [Train] loss: 0.3932, score: 0.9375
epoch: 2, iter: 1100/3125, total_iter: 7351
  [Train] loss: 0.6734, score: 0.9375
epoch: 2, iter: 1200/3125, total_iter: 7451
  [Train] loss: 0.7117, score: 0.9375

[Evaluation at iteration 7500]
  [Dev] loss: 0.2076, score: 0.9415
  🎉 Best accuracy updated: 0.93660 --> 0.94150
epoch: 2, iter: 1300/3125, total_iter: 7551
  [Train] loss: 0.1019, score: 0.9375
epoch: 2, iter: 1400/3125, total_iter: 7651
  [Train] loss: 0.0249, score: 1.0000
epoch: 2, iter: 1500/3125, total_iter: 7751
  [Train] loss: 0.0807, score: 0.9375
epoch: 2, iter: 1600/3125, total_iter: 7851
  [Train] loss: 0.1775, score: 0.9375
epoch: 2, iter: 1700/3125, total_iter: 7951
  [Train] loss: 1.3339, score: 0.7500

[Evaluation at iteration 8000]
  [Dev] loss: 0.2002, score: 0.9425
  🎉 Best accuracy updated: 0.94150 --> 0.94250
epoch: 2, iter: 1800/3125, total_iter: 8051
  [Train] loss: 0.1150, score: 0.9375
epoch: 2, iter: 1900/3125, total_iter: 8151
  [Train] loss: 0.0743, score: 1.0000
epoch: 2, iter: 2000/3125, total_iter: 8251
  [Train] loss: 0.1469, score: 0.9375
epoch: 2, iter: 2100/3125, total_iter: 8351
  [Train] loss: 0.0880, score: 1.0000
epoch: 2, iter: 2200/3125, total_iter: 8451
  [Train] loss: 0.0542, score: 1.0000

[Evaluation at iteration 8500]
  [Dev] loss: 0.2001, score: 0.9417
epoch: 2, iter: 2300/3125, total_iter: 8551
  [Train] loss: 0.2277, score: 1.0000
epoch: 2, iter: 2400/3125, total_iter: 8651
  [Train] loss: 0.1691, score: 0.8750
epoch: 2, iter: 2500/3125, total_iter: 8751
  [Train] loss: 0.0803, score: 0.9375
epoch: 2, iter: 2600/3125, total_iter: 8851
  [Train] loss: 0.0498, score: 1.0000
epoch: 2, iter: 2700/3125, total_iter: 8951
  [Train] loss: 0.0868, score: 1.0000

[Evaluation at iteration 9000]
  [Dev] loss: 0.1866, score: 0.9459
  🎉 Best accuracy updated: 0.94250 --> 0.94590
epoch: 2, iter: 2800/3125, total_iter: 9051
  [Train] loss: 0.1031, score: 1.0000
epoch: 2, iter: 2900/3125, total_iter: 9151
  [Train] loss: 0.0983, score: 0.9375
epoch: 2, iter: 3000/3125, total_iter: 9251
  [Train] loss: 0.3565, score: 0.8750
epoch: 2, iter: 3100/3125, total_iter: 9351
  [Train] loss: 0.2339, score: 0.9375
epoch: 3, iter: 0/3125, total_iter: 9376
  [Train] loss: 0.0323, score: 1.0000
epoch: 3, iter: 100/3125, total_iter: 9476
  [Train] loss: 0.0410, score: 1.0000

[Evaluation at iteration 9500]
  [Dev] loss: 0.1783, score: 0.9495
  🎉 Best accuracy updated: 0.94590 --> 0.94950
epoch: 3, iter: 200/3125, total_iter: 9576
  [Train] loss: 0.1162, score: 1.0000
epoch: 3, iter: 300/3125, total_iter: 9676
  [Train] loss: 0.0929, score: 1.0000
epoch: 3, iter: 400/3125, total_iter: 9776
  [Train] loss: 0.0410, score: 1.0000
epoch: 3, iter: 500/3125, total_iter: 9876
  [Train] loss: 0.0288, score: 1.0000
epoch: 3, iter: 600/3125, total_iter: 9976
  [Train] loss: 0.1353, score: 1.0000

[Evaluation at iteration 10000]
  [Dev] loss: 0.1787, score: 0.9482
epoch: 3, iter: 700/3125, total_iter: 10076
  [Train] loss: 0.0763, score: 1.0000
epoch: 3, iter: 800/3125, total_iter: 10176
  [Train] loss: 0.1079, score: 0.9375
epoch: 3, iter: 900/3125, total_iter: 10276
  [Train] loss: 0.1584, score: 0.8750
epoch: 3, iter: 1000/3125, total_iter: 10376
  [Train] loss: 0.3070, score: 0.9375
epoch: 3, iter: 1100/3125, total_iter: 10476
  [Train] loss: 0.1097, score: 0.9375

[Evaluation at iteration 10500]
  [Dev] loss: 0.1707, score: 0.9502
  🎉 Best accuracy updated: 0.94950 --> 0.95020
epoch: 3, iter: 1200/3125, total_iter: 10576
  [Train] loss: 0.1026, score: 0.9375
epoch: 3, iter: 1300/3125, total_iter: 10676
  [Train] loss: 0.3758, score: 0.9375
epoch: 3, iter: 1400/3125, total_iter: 10776
  [Train] loss: 0.0242, score: 1.0000
epoch: 3, iter: 1500/3125, total_iter: 10876
  [Train] loss: 0.3198, score: 0.9375
epoch: 3, iter: 1600/3125, total_iter: 10976
  [Train] loss: 0.1133, score: 0.9375

[Evaluation at iteration 11000]
  [Dev] loss: 0.1654, score: 0.9518
  🎉 Best accuracy updated: 0.95020 --> 0.95180
epoch: 3, iter: 1700/3125, total_iter: 11076
  [Train] loss: 0.0235, score: 1.0000
epoch: 3, iter: 1800/3125, total_iter: 11176
  [Train] loss: 0.2035, score: 0.9375
epoch: 3, iter: 1900/3125, total_iter: 11276
  [Train] loss: 0.1663, score: 0.9375
epoch: 3, iter: 2000/3125, total_iter: 11376
  [Train] loss: 0.4597, score: 0.8750
epoch: 3, iter: 2100/3125, total_iter: 11476
  [Train] loss: 0.3870, score: 0.8125

[Evaluation at iteration 11500]
  [Dev] loss: 0.1610, score: 0.9534
  🎉 Best accuracy updated: 0.95180 --> 0.95340
epoch: 3, iter: 2200/3125, total_iter: 11576
  [Train] loss: 0.5191, score: 0.8750
epoch: 3, iter: 2300/3125, total_iter: 11676
  [Train] loss: 0.0263, score: 1.0000
epoch: 3, iter: 2400/3125, total_iter: 11776
  [Train] loss: 0.4910, score: 0.8750
epoch: 3, iter: 2500/3125, total_iter: 11876
  [Train] loss: 0.1251, score: 0.9375
epoch: 3, iter: 2600/3125, total_iter: 11976
  [Train] loss: 0.3497, score: 0.9375

[Evaluation at iteration 12000]
  [Dev] loss: 0.1542, score: 0.9542
  🎉 Best accuracy updated: 0.95340 --> 0.95420
epoch: 3, iter: 2700/3125, total_iter: 12076
  [Train] loss: 0.1249, score: 0.9375
epoch: 3, iter: 2800/3125, total_iter: 12176
  [Train] loss: 0.2963, score: 0.9375
epoch: 3, iter: 2900/3125, total_iter: 12276
  [Train] loss: 0.1600, score: 0.9375
epoch: 3, iter: 3000/3125, total_iter: 12376
  [Train] loss: 0.1413, score: 0.9375
epoch: 3, iter: 3100/3125, total_iter: 12476
  [Train] loss: 0.0627, score: 1.0000

[Evaluation at iteration 12500]
  [Dev] loss: 0.1536, score: 0.9547
  🎉 Best accuracy updated: 0.95420 --> 0.95470
epoch: 4, iter: 0/3125, total_iter: 12501
  [Train] loss: 0.1689, score: 0.8750
epoch: 4, iter: 100/3125, total_iter: 12601
  [Train] loss: 0.4670, score: 0.8750
epoch: 4, iter: 200/3125, total_iter: 12701
  [Train] loss: 0.3063, score: 0.9375
epoch: 4, iter: 300/3125, total_iter: 12801
  [Train] loss: 0.1626, score: 0.8750
epoch: 4, iter: 400/3125, total_iter: 12901
  [Train] loss: 0.0783, score: 0.9375

[Evaluation at iteration 13000]
  [Dev] loss: 0.1583, score: 0.9522
epoch: 4, iter: 500/3125, total_iter: 13001
  [Train] loss: 0.0544, score: 1.0000
epoch: 4, iter: 600/3125, total_iter: 13101
  [Train] loss: 0.3226, score: 0.8750
epoch: 4, iter: 700/3125, total_iter: 13201
  [Train] loss: 0.0225, score: 1.0000
epoch: 4, iter: 800/3125, total_iter: 13301
  [Train] loss: 0.0359, score: 1.0000
epoch: 4, iter: 900/3125, total_iter: 13401
  [Train] loss: 0.0337, score: 1.0000

[Evaluation at iteration 13500]
  [Dev] loss: 0.1477, score: 0.9561
  🎉 Best accuracy updated: 0.95470 --> 0.95610
epoch: 4, iter: 1000/3125, total_iter: 13501
  [Train] loss: 0.0683, score: 1.0000
epoch: 4, iter: 1100/3125, total_iter: 13601
  [Train] loss: 0.0512, score: 1.0000
epoch: 4, iter: 1200/3125, total_iter: 13701
  [Train] loss: 0.2294, score: 0.9375
epoch: 4, iter: 1300/3125, total_iter: 13801
  [Train] loss: 0.0241, score: 1.0000
epoch: 4, iter: 1400/3125, total_iter: 13901
  [Train] loss: 0.3449, score: 0.9375

[Evaluation at iteration 14000]
  [Dev] loss: 0.1447, score: 0.9590
  🎉 Best accuracy updated: 0.95610 --> 0.95900
epoch: 4, iter: 1500/3125, total_iter: 14001
  [Train] loss: 0.0291, score: 1.0000
epoch: 4, iter: 1600/3125, total_iter: 14101
  [Train] loss: 0.0415, score: 1.0000
epoch: 4, iter: 1700/3125, total_iter: 14201
  [Train] loss: 0.1280, score: 0.9375
epoch: 4, iter: 1800/3125, total_iter: 14301
  [Train] loss: 0.0229, score: 1.0000
epoch: 4, iter: 1900/3125, total_iter: 14401
  [Train] loss: 0.0435, score: 1.0000

[Evaluation at iteration 14500]
  [Dev] loss: 0.1336, score: 0.9614
  🎉 Best accuracy updated: 0.95900 --> 0.96140
epoch: 4, iter: 2000/3125, total_iter: 14501
  [Train] loss: 0.0705, score: 1.0000
epoch: 4, iter: 2100/3125, total_iter: 14601
  [Train] loss: 0.0356, score: 1.0000
epoch: 4, iter: 2200/3125, total_iter: 14701
  [Train] loss: 0.0791, score: 1.0000
epoch: 4, iter: 2300/3125, total_iter: 14801
  [Train] loss: 0.1626, score: 0.9375
epoch: 4, iter: 2400/3125, total_iter: 14901
  [Train] loss: 0.0461, score: 1.0000

[Evaluation at iteration 15000]
  [Dev] loss: 0.1413, score: 0.9581
epoch: 4, iter: 2500/3125, total_iter: 15001
  [Train] loss: 0.0122, score: 1.0000
epoch: 4, iter: 2600/3125, total_iter: 15101
  [Train] loss: 0.1480, score: 0.9375
epoch: 4, iter: 2700/3125, total_iter: 15201
  [Train] loss: 0.1339, score: 0.9375
epoch: 4, iter: 2800/3125, total_iter: 15301
  [Train] loss: 0.3774, score: 0.9375
epoch: 4, iter: 2900/3125, total_iter: 15401
  [Train] loss: 0.2618, score: 0.9375

[Evaluation at iteration 15500]
  [Dev] loss: 0.1281, score: 0.9627
  🎉 Best accuracy updated: 0.96140 --> 0.96270
epoch: 4, iter: 3000/3125, total_iter: 15501
  [Train] loss: 0.3421, score: 0.8750
epoch: 4, iter: 3100/3125, total_iter: 15601
  [Train] loss: 0.0261, score: 1.0000

==================================================
Training completed! Best validation accuracy: 0.9627
==================================================
```

## None, combinedCNN
```
PS C:\Users\吴羽茜\Desktop\Project1-2026\PJ1\codes> python train_combined.py
Creating augmented dataset with combined transformation (translate + rotate)...
Original training samples: 50000
Augmented training samples: 100000
epoch: 0, iter: 0/6250, total_iter: 1
  [Train] loss: 2.3021, score: 0.1250
epoch: 0, iter: 100/6250, total_iter: 101
  [Train] loss: 2.3071, score: 0.0000
epoch: 0, iter: 200/6250, total_iter: 201
  [Train] loss: 2.2950, score: 0.4375
epoch: 0, iter: 300/6250, total_iter: 301
  [Train] loss: 2.2840, score: 0.5000
epoch: 0, iter: 400/6250, total_iter: 401
  [Train] loss: 2.2857, score: 0.1250

[Evaluation at iteration 500]
  [Dev] loss: 2.2598, score: 0.3575
  🎉 Best accuracy updated: 0.00000 --> 0.35750
epoch: 0, iter: 500/6250, total_iter: 501
  [Train] loss: 2.2835, score: 0.1250
epoch: 0, iter: 600/6250, total_iter: 601
  [Train] loss: 2.2383, score: 0.3125
epoch: 0, iter: 700/6250, total_iter: 701
  [Train] loss: 2.2196, score: 0.3750
epoch: 0, iter: 800/6250, total_iter: 801
  [Train] loss: 2.1282, score: 0.3750
epoch: 0, iter: 900/6250, total_iter: 901
  [Train] loss: 2.0850, score: 0.4375

[Evaluation at iteration 1000]
  [Dev] loss: 1.5248, score: 0.7147
  🎉 Best accuracy updated: 0.35750 --> 0.71470
epoch: 0, iter: 1000/6250, total_iter: 1001
  [Train] loss: 1.6025, score: 0.5000
epoch: 0, iter: 1100/6250, total_iter: 1101
  [Train] loss: 1.1796, score: 0.6875
epoch: 0, iter: 1200/6250, total_iter: 1201
  [Train] loss: 0.9626, score: 0.8125
epoch: 0, iter: 1300/6250, total_iter: 1301
  [Train] loss: 0.5968, score: 0.8750
epoch: 0, iter: 1400/6250, total_iter: 1401
  [Train] loss: 1.3498, score: 0.6875

[Evaluation at iteration 1500]
  [Dev] loss: 0.6020, score: 0.8411
  🎉 Best accuracy updated: 0.71470 --> 0.84110
epoch: 0, iter: 1500/6250, total_iter: 1501
  [Train] loss: 0.5360, score: 0.8750
epoch: 0, iter: 1600/6250, total_iter: 1601
  [Train] loss: 1.0779, score: 0.5625
epoch: 0, iter: 1700/6250, total_iter: 1701
  [Train] loss: 0.5334, score: 0.8750
epoch: 0, iter: 1800/6250, total_iter: 1801
  [Train] loss: 0.3978, score: 0.8750
epoch: 0, iter: 1900/6250, total_iter: 1901
  [Train] loss: 0.6883, score: 0.7500

[Evaluation at iteration 2000]
  [Dev] loss: 0.4698, score: 0.8712
  🎉 Best accuracy updated: 0.84110 --> 0.87120
epoch: 0, iter: 2000/6250, total_iter: 2001
  [Train] loss: 0.6369, score: 0.8125
epoch: 0, iter: 2100/6250, total_iter: 2101
  [Train] loss: 0.8766, score: 0.6875
epoch: 0, iter: 2200/6250, total_iter: 2201
  [Train] loss: 0.6729, score: 0.7500
epoch: 0, iter: 2300/6250, total_iter: 2301
  [Train] loss: 0.6017, score: 0.7500
epoch: 0, iter: 2400/6250, total_iter: 2401
  [Train] loss: 1.2008, score: 0.6250

[Evaluation at iteration 2500]
  [Dev] loss: 0.4169, score: 0.8900
  🎉 Best accuracy updated: 0.87120 --> 0.89000
epoch: 0, iter: 2500/6250, total_iter: 2501
  [Train] loss: 0.4741, score: 0.8750
epoch: 0, iter: 2600/6250, total_iter: 2601
  [Train] loss: 0.7398, score: 0.7500
epoch: 0, iter: 2700/6250, total_iter: 2701
  [Train] loss: 0.8647, score: 0.6875
epoch: 0, iter: 2800/6250, total_iter: 2801
  [Train] loss: 0.6020, score: 0.7500
epoch: 0, iter: 2900/6250, total_iter: 2901
  [Train] loss: 0.5489, score: 0.8125

[Evaluation at iteration 3000]
  [Dev] loss: 0.3826, score: 0.8975
  🎉 Best accuracy updated: 0.89000 --> 0.89750
epoch: 0, iter: 3000/6250, total_iter: 3001
  [Train] loss: 0.5977, score: 0.7500
epoch: 0, iter: 3100/6250, total_iter: 3101
  [Train] loss: 0.4250, score: 0.8750
epoch: 0, iter: 3200/6250, total_iter: 3201
  [Train] loss: 0.4676, score: 0.8750
epoch: 0, iter: 3300/6250, total_iter: 3301
  [Train] loss: 0.5873, score: 0.6250
epoch: 0, iter: 3400/6250, total_iter: 3401
  [Train] loss: 0.5584, score: 0.8125

[Evaluation at iteration 3500]
  [Dev] loss: 0.3436, score: 0.9043
  🎉 Best accuracy updated: 0.89750 --> 0.90430
epoch: 0, iter: 3500/6250, total_iter: 3501
  [Train] loss: 0.3553, score: 0.9375
epoch: 0, iter: 3600/6250, total_iter: 3601
  [Train] loss: 0.4627, score: 0.8125
epoch: 0, iter: 3700/6250, total_iter: 3701
  [Train] loss: 0.5169, score: 0.8125
epoch: 0, iter: 3800/6250, total_iter: 3801
  [Train] loss: 0.2498, score: 0.8750
epoch: 0, iter: 3900/6250, total_iter: 3901
  [Train] loss: 0.4452, score: 0.8125

[Evaluation at iteration 4000]
  [Dev] loss: 0.3034, score: 0.9184
  🎉 Best accuracy updated: 0.90430 --> 0.91840
epoch: 0, iter: 4000/6250, total_iter: 4001
  [Train] loss: 0.6762, score: 0.7500
epoch: 0, iter: 4100/6250, total_iter: 4101
  [Train] loss: 0.5893, score: 0.8125
epoch: 0, iter: 4200/6250, total_iter: 4201
  [Train] loss: 0.3423, score: 1.0000
epoch: 0, iter: 4300/6250, total_iter: 4301
  [Train] loss: 0.2175, score: 1.0000
epoch: 0, iter: 4400/6250, total_iter: 4401
  [Train] loss: 0.4411, score: 0.9375

[Evaluation at iteration 4500]
  [Dev] loss: 0.2806, score: 0.9230
  🎉 Best accuracy updated: 0.91840 --> 0.92300
epoch: 0, iter: 4500/6250, total_iter: 4501
  [Train] loss: 0.2948, score: 0.9375
epoch: 0, iter: 4600/6250, total_iter: 4601
  [Train] loss: 0.2512, score: 0.9375
epoch: 0, iter: 4700/6250, total_iter: 4701
  [Train] loss: 0.2944, score: 0.9375
epoch: 0, iter: 4800/6250, total_iter: 4801
  [Train] loss: 0.2915, score: 0.9375
epoch: 0, iter: 4900/6250, total_iter: 4901
  [Train] loss: 0.4260, score: 0.8750

[Evaluation at iteration 5000]
  [Dev] loss: 0.2500, score: 0.9356
  🎉 Best accuracy updated: 0.92300 --> 0.93560
epoch: 0, iter: 5000/6250, total_iter: 5001
  [Train] loss: 0.3374, score: 0.9375
epoch: 0, iter: 5100/6250, total_iter: 5101
  [Train] loss: 0.4132, score: 0.8750
epoch: 0, iter: 5200/6250, total_iter: 5201
  [Train] loss: 0.4172, score: 0.7500
epoch: 0, iter: 5300/6250, total_iter: 5301
  [Train] loss: 0.5508, score: 0.7500
epoch: 0, iter: 5400/6250, total_iter: 5401
  [Train] loss: 0.4767, score: 0.8750

[Evaluation at iteration 5500]
  [Dev] loss: 0.2378, score: 0.9374
  🎉 Best accuracy updated: 0.93560 --> 0.93740
epoch: 0, iter: 5500/6250, total_iter: 5501
  [Train] loss: 0.4572, score: 0.8750
epoch: 0, iter: 5600/6250, total_iter: 5601
  [Train] loss: 1.0037, score: 0.8125
epoch: 0, iter: 5700/6250, total_iter: 5701
  [Train] loss: 0.1451, score: 1.0000
epoch: 0, iter: 5800/6250, total_iter: 5801
  [Train] loss: 0.3641, score: 0.8750
epoch: 0, iter: 5900/6250, total_iter: 5901
  [Train] loss: 0.4097, score: 0.8750

[Evaluation at iteration 6000]
  [Dev] loss: 0.2021, score: 0.9461
  🎉 Best accuracy updated: 0.93740 --> 0.94610
epoch: 0, iter: 6000/6250, total_iter: 6001
  [Train] loss: 0.2301, score: 0.9375
epoch: 0, iter: 6100/6250, total_iter: 6101
  [Train] loss: 0.1981, score: 0.8750
epoch: 0, iter: 6200/6250, total_iter: 6201
  [Train] loss: 0.6577, score: 0.8750
epoch: 1, iter: 0/6250, total_iter: 6251
  [Train] loss: 0.4483, score: 0.8750
epoch: 1, iter: 100/6250, total_iter: 6351
  [Train] loss: 0.3642, score: 0.8750
epoch: 1, iter: 200/6250, total_iter: 6451
  [Train] loss: 0.5049, score: 0.6875

[Evaluation at iteration 6500]
  [Dev] loss: 0.1833, score: 0.9500
  🎉 Best accuracy updated: 0.94610 --> 0.95000
epoch: 1, iter: 300/6250, total_iter: 6551
  [Train] loss: 0.2718, score: 0.9375
epoch: 1, iter: 400/6250, total_iter: 6651
  [Train] loss: 0.0922, score: 1.0000
epoch: 1, iter: 500/6250, total_iter: 6751
  [Train] loss: 0.2603, score: 0.9375
epoch: 1, iter: 600/6250, total_iter: 6851
  [Train] loss: 0.5233, score: 0.8750
epoch: 1, iter: 700/6250, total_iter: 6951
  [Train] loss: 0.2319, score: 0.9375

[Evaluation at iteration 7000]
  [Dev] loss: 0.1804, score: 0.9504
  🎉 Best accuracy updated: 0.95000 --> 0.95040
epoch: 1, iter: 800/6250, total_iter: 7051
  [Train] loss: 0.3773, score: 0.8750
epoch: 1, iter: 900/6250, total_iter: 7151
  [Train] loss: 0.1562, score: 0.9375
epoch: 1, iter: 1000/6250, total_iter: 7251
  [Train] loss: 0.1802, score: 1.0000
epoch: 1, iter: 1100/6250, total_iter: 7351
  [Train] loss: 0.3727, score: 0.8750
epoch: 1, iter: 1200/6250, total_iter: 7451
  [Train] loss: 0.0646, score: 1.0000

[Evaluation at iteration 7500]
  [Dev] loss: 0.1681, score: 0.9525
  🎉 Best accuracy updated: 0.95040 --> 0.95250
epoch: 1, iter: 1300/6250, total_iter: 7551
  [Train] loss: 0.0653, score: 1.0000
epoch: 1, iter: 1400/6250, total_iter: 7651
  [Train] loss: 0.5041, score: 0.9375
epoch: 1, iter: 1500/6250, total_iter: 7751
  [Train] loss: 0.1459, score: 0.9375
epoch: 1, iter: 1600/6250, total_iter: 7851
  [Train] loss: 0.2059, score: 0.9375
epoch: 1, iter: 1700/6250, total_iter: 7951
  [Train] loss: 0.4686, score: 0.9375

[Evaluation at iteration 8000]
  [Dev] loss: 0.1555, score: 0.9587
  🎉 Best accuracy updated: 0.95250 --> 0.95870
epoch: 1, iter: 1800/6250, total_iter: 8051
  [Train] loss: 0.2696, score: 0.8750
epoch: 1, iter: 1900/6250, total_iter: 8151
  [Train] loss: 0.1331, score: 0.9375
epoch: 1, iter: 2000/6250, total_iter: 8251
  [Train] loss: 0.1272, score: 1.0000
epoch: 1, iter: 2100/6250, total_iter: 8351
  [Train] loss: 0.1615, score: 1.0000
epoch: 1, iter: 2200/6250, total_iter: 8451
  [Train] loss: 0.3236, score: 0.8125

[Evaluation at iteration 8500]
  [Dev] loss: 0.1598, score: 0.9549
epoch: 1, iter: 2300/6250, total_iter: 8551
  [Train] loss: 0.0242, score: 1.0000
epoch: 1, iter: 2400/6250, total_iter: 8651
  [Train] loss: 0.1183, score: 0.9375
epoch: 1, iter: 2500/6250, total_iter: 8751
  [Train] loss: 0.1272, score: 1.0000
epoch: 1, iter: 2600/6250, total_iter: 8851
  [Train] loss: 0.1228, score: 1.0000
epoch: 1, iter: 2700/6250, total_iter: 8951
  [Train] loss: 0.1412, score: 0.9375

[Evaluation at iteration 9000]
  [Dev] loss: 0.1464, score: 0.9592
  🎉 Best accuracy updated: 0.95870 --> 0.95920
epoch: 1, iter: 2800/6250, total_iter: 9051
  [Train] loss: 0.0622, score: 1.0000
epoch: 1, iter: 2900/6250, total_iter: 9151
  [Train] loss: 0.2499, score: 0.9375
epoch: 1, iter: 3000/6250, total_iter: 9251
  [Train] loss: 0.2371, score: 0.8750
epoch: 1, iter: 3100/6250, total_iter: 9351
  [Train] loss: 0.1820, score: 1.0000
epoch: 1, iter: 3200/6250, total_iter: 9451
  [Train] loss: 0.0449, score: 1.0000

[Evaluation at iteration 9500]
  [Dev] loss: 0.1716, score: 0.9514
epoch: 1, iter: 3300/6250, total_iter: 9551
  [Train] loss: 0.1194, score: 1.0000
epoch: 1, iter: 3400/6250, total_iter: 9651
  [Train] loss: 0.5913, score: 0.8750
epoch: 1, iter: 3500/6250, total_iter: 9751
  [Train] loss: 0.0757, score: 1.0000
epoch: 1, iter: 3600/6250, total_iter: 9851
  [Train] loss: 0.2645, score: 0.9375
epoch: 1, iter: 3700/6250, total_iter: 9951
  [Train] loss: 0.1981, score: 0.9375

[Evaluation at iteration 10000]
  [Dev] loss: 0.1420, score: 0.9600
  🎉 Best accuracy updated: 0.95920 --> 0.96000
epoch: 1, iter: 3800/6250, total_iter: 10051
  [Train] loss: 0.1774, score: 0.9375
epoch: 1, iter: 3900/6250, total_iter: 10151
  [Train] loss: 0.1544, score: 0.9375
epoch: 1, iter: 4000/6250, total_iter: 10251
  [Train] loss: 0.1882, score: 0.8750
epoch: 1, iter: 4100/6250, total_iter: 10351
  [Train] loss: 0.1165, score: 1.0000
epoch: 1, iter: 4200/6250, total_iter: 10451
  [Train] loss: 0.2458, score: 0.9375

[Evaluation at iteration 10500]
  [Dev] loss: 0.1380, score: 0.9594
epoch: 1, iter: 4300/6250, total_iter: 10551
  [Train] loss: 0.1020, score: 1.0000
epoch: 1, iter: 4400/6250, total_iter: 10651
  [Train] loss: 0.2291, score: 0.9375
epoch: 1, iter: 4500/6250, total_iter: 10751
  [Train] loss: 0.2862, score: 0.8750
epoch: 1, iter: 4600/6250, total_iter: 10851
  [Train] loss: 0.0363, score: 1.0000
epoch: 1, iter: 4700/6250, total_iter: 10951
  [Train] loss: 0.0911, score: 1.0000

[Evaluation at iteration 11000]
  [Dev] loss: 0.1221, score: 0.9655
  🎉 Best accuracy updated: 0.96000 --> 0.96550
epoch: 1, iter: 4800/6250, total_iter: 11051
  [Train] loss: 0.0808, score: 1.0000
epoch: 1, iter: 4900/6250, total_iter: 11151
  [Train] loss: 0.0948, score: 1.0000
epoch: 1, iter: 5000/6250, total_iter: 11251
  [Train] loss: 0.6333, score: 0.9375
epoch: 1, iter: 5100/6250, total_iter: 11351
  [Train] loss: 0.3395, score: 0.8750
epoch: 1, iter: 5200/6250, total_iter: 11451
  [Train] loss: 0.0442, score: 1.0000

[Evaluation at iteration 11500]
  [Dev] loss: 0.1167, score: 0.9668
  🎉 Best accuracy updated: 0.96550 --> 0.96680
epoch: 1, iter: 5300/6250, total_iter: 11551
  [Train] loss: 0.0772, score: 1.0000
epoch: 1, iter: 5400/6250, total_iter: 11651
  [Train] loss: 0.0804, score: 1.0000
epoch: 1, iter: 5500/6250, total_iter: 11751
  [Train] loss: 0.3235, score: 0.8750
epoch: 1, iter: 5600/6250, total_iter: 11851
  [Train] loss: 0.2527, score: 0.8750
epoch: 1, iter: 5700/6250, total_iter: 11951
  [Train] loss: 0.1953, score: 0.9375

[Evaluation at iteration 12000]
  [Dev] loss: 0.1171, score: 0.9682
  🎉 Best accuracy updated: 0.96680 --> 0.96820
epoch: 1, iter: 5800/6250, total_iter: 12051
  [Train] loss: 0.1676, score: 0.9375
epoch: 1, iter: 5900/6250, total_iter: 12151
  [Train] loss: 0.0098, score: 1.0000
epoch: 1, iter: 6000/6250, total_iter: 12251
  [Train] loss: 0.0604, score: 1.0000
epoch: 1, iter: 6100/6250, total_iter: 12351
  [Train] loss: 0.0871, score: 1.0000
epoch: 1, iter: 6200/6250, total_iter: 12451
  [Train] loss: 0.3516, score: 0.9375

[Evaluation at iteration 12500]
  [Dev] loss: 0.1234, score: 0.9647
epoch: 2, iter: 0/6250, total_iter: 12501
  [Train] loss: 0.2342, score: 0.8750
epoch: 2, iter: 100/6250, total_iter: 12601
  [Train] loss: 0.0218, score: 1.0000
epoch: 2, iter: 200/6250, total_iter: 12701
  [Train] loss: 0.3250, score: 0.8750
epoch: 2, iter: 300/6250, total_iter: 12801
  [Train] loss: 0.6397, score: 0.9375
epoch: 2, iter: 400/6250, total_iter: 12901
  [Train] loss: 0.2415, score: 0.8750

[Evaluation at iteration 13000]
  [Dev] loss: 0.1133, score: 0.9668
epoch: 2, iter: 500/6250, total_iter: 13001
  [Train] loss: 0.0229, score: 1.0000
epoch: 2, iter: 600/6250, total_iter: 13101
  [Train] loss: 0.4176, score: 0.8125
epoch: 2, iter: 700/6250, total_iter: 13201
  [Train] loss: 0.1185, score: 0.9375
epoch: 2, iter: 800/6250, total_iter: 13301
  [Train] loss: 0.1169, score: 1.0000
epoch: 2, iter: 900/6250, total_iter: 13401
  [Train] loss: 0.3298, score: 0.8750

[Evaluation at iteration 13500]
  [Dev] loss: 0.1105, score: 0.9680
epoch: 2, iter: 1000/6250, total_iter: 13501
  [Train] loss: 0.1300, score: 0.9375
epoch: 2, iter: 1100/6250, total_iter: 13601
  [Train] loss: 0.0400, score: 1.0000
epoch: 2, iter: 1200/6250, total_iter: 13701
  [Train] loss: 0.2955, score: 0.8750
epoch: 2, iter: 1300/6250, total_iter: 13801
  [Train] loss: 0.1324, score: 0.9375
epoch: 2, iter: 1400/6250, total_iter: 13901
  [Train] loss: 0.1150, score: 1.0000

[Evaluation at iteration 14000]
  [Dev] loss: 0.1113, score: 0.9667
epoch: 2, iter: 1500/6250, total_iter: 14001
  [Train] loss: 0.2086, score: 0.9375
epoch: 2, iter: 1600/6250, total_iter: 14101
  [Train] loss: 0.1809, score: 0.8750
epoch: 2, iter: 1700/6250, total_iter: 14201
  [Train] loss: 0.2427, score: 0.8750
epoch: 2, iter: 1800/6250, total_iter: 14301
  [Train] loss: 0.0763, score: 1.0000
epoch: 2, iter: 1900/6250, total_iter: 14401
  [Train] loss: 0.0704, score: 1.0000

[Evaluation at iteration 14500]
  [Dev] loss: 0.1060, score: 0.9698
  🎉 Best accuracy updated: 0.96820 --> 0.96980
epoch: 2, iter: 2000/6250, total_iter: 14501
  [Train] loss: 0.0776, score: 1.0000
epoch: 2, iter: 2100/6250, total_iter: 14601
  [Train] loss: 0.0188, score: 1.0000
epoch: 2, iter: 2200/6250, total_iter: 14701
  [Train] loss: 0.0913, score: 0.9375
epoch: 2, iter: 2300/6250, total_iter: 14801
  [Train] loss: 0.2733, score: 0.8750
epoch: 2, iter: 2400/6250, total_iter: 14901
  [Train] loss: 0.2413, score: 0.8750

[Evaluation at iteration 15000]
  [Dev] loss: 0.1136, score: 0.9678
epoch: 2, iter: 2500/6250, total_iter: 15001
  [Train] loss: 0.0271, score: 1.0000
epoch: 2, iter: 2600/6250, total_iter: 15101
  [Train] loss: 0.0235, score: 1.0000
epoch: 2, iter: 2700/6250, total_iter: 15201
  [Train] loss: 0.0259, score: 1.0000
epoch: 2, iter: 2800/6250, total_iter: 15301
  [Train] loss: 0.0179, score: 1.0000
epoch: 2, iter: 2900/6250, total_iter: 15401
  [Train] loss: 0.1359, score: 0.9375

[Evaluation at iteration 15500]
  [Dev] loss: 0.1063, score: 0.9693
epoch: 2, iter: 3000/6250, total_iter: 15501
  [Train] loss: 0.0205, score: 1.0000
epoch: 2, iter: 3100/6250, total_iter: 15601
  [Train] loss: 0.0281, score: 1.0000
epoch: 2, iter: 3200/6250, total_iter: 15701
  [Train] loss: 0.1674, score: 0.8750
epoch: 2, iter: 3300/6250, total_iter: 15801
  [Train] loss: 0.0524, score: 1.0000
epoch: 2, iter: 3400/6250, total_iter: 15901
  [Train] loss: 0.0613, score: 1.0000

[Evaluation at iteration 16000]
  [Dev] loss: 0.1101, score: 0.9678
epoch: 2, iter: 3500/6250, total_iter: 16001
  [Train] loss: 0.1793, score: 0.8750
epoch: 2, iter: 3600/6250, total_iter: 16101
  [Train] loss: 0.0108, score: 1.0000
epoch: 2, iter: 3700/6250, total_iter: 16201
  [Train] loss: 0.1507, score: 0.9375
epoch: 2, iter: 3800/6250, total_iter: 16301
  [Train] loss: 0.0297, score: 1.0000
epoch: 2, iter: 3900/6250, total_iter: 16401
  [Train] loss: 0.0556, score: 1.0000

[Evaluation at iteration 16500]
  [Dev] loss: 0.0985, score: 0.9717
  🎉 Best accuracy updated: 0.96980 --> 0.97170
epoch: 2, iter: 4000/6250, total_iter: 16501
  [Train] loss: 0.0861, score: 1.0000
epoch: 2, iter: 4100/6250, total_iter: 16601
  [Train] loss: 0.4287, score: 0.9375
epoch: 2, iter: 4200/6250, total_iter: 16701
  [Train] loss: 0.2863, score: 0.8750
epoch: 2, iter: 4300/6250, total_iter: 16801
  [Train] loss: 0.1016, score: 0.9375
epoch: 2, iter: 4400/6250, total_iter: 16901
  [Train] loss: 0.0657, score: 1.0000

[Evaluation at iteration 17000]
  [Dev] loss: 0.0988, score: 0.9714
epoch: 2, iter: 4500/6250, total_iter: 17001
  [Train] loss: 0.0520, score: 1.0000
epoch: 2, iter: 4600/6250, total_iter: 17101
  [Train] loss: 0.0457, score: 1.0000
epoch: 2, iter: 4700/6250, total_iter: 17201
  [Train] loss: 0.0319, score: 1.0000
epoch: 2, iter: 4800/6250, total_iter: 17301
  [Train] loss: 0.0681, score: 1.0000
epoch: 2, iter: 4900/6250, total_iter: 17401
  [Train] loss: 0.0246, score: 1.0000

[Evaluation at iteration 17500]
  [Dev] loss: 0.0985, score: 0.9701
epoch: 2, iter: 5000/6250, total_iter: 17501
  [Train] loss: 0.2300, score: 0.8750
epoch: 2, iter: 5100/6250, total_iter: 17601
  [Train] loss: 0.0171, score: 1.0000
epoch: 2, iter: 5200/6250, total_iter: 17701
  [Train] loss: 0.9073, score: 0.8125
epoch: 2, iter: 5300/6250, total_iter: 17801
  [Train] loss: 0.0325, score: 1.0000
epoch: 2, iter: 5400/6250, total_iter: 17901
  [Train] loss: 0.1524, score: 0.9375

[Evaluation at iteration 18000]
  [Dev] loss: 0.0943, score: 0.9726
  🎉 Best accuracy updated: 0.97170 --> 0.97260
epoch: 2, iter: 5500/6250, total_iter: 18001
  [Train] loss: 0.0823, score: 1.0000
epoch: 2, iter: 5600/6250, total_iter: 18101
  [Train] loss: 0.1726, score: 0.9375
epoch: 2, iter: 5700/6250, total_iter: 18201
  [Train] loss: 0.0234, score: 1.0000
epoch: 2, iter: 5800/6250, total_iter: 18301
  [Train] loss: 0.0321, score: 1.0000
epoch: 2, iter: 5900/6250, total_iter: 18401
  [Train] loss: 0.3507, score: 0.9375

[Evaluation at iteration 18500]
  [Dev] loss: 0.1019, score: 0.9682
epoch: 2, iter: 6000/6250, total_iter: 18501
  [Train] loss: 0.3769, score: 0.9375
epoch: 2, iter: 6100/6250, total_iter: 18601
  [Train] loss: 0.3366, score: 0.9375
epoch: 2, iter: 6200/6250, total_iter: 18701
  [Train] loss: 0.0762, score: 1.0000
epoch: 3, iter: 0/6250, total_iter: 18751
  [Train] loss: 0.0662, score: 1.0000
epoch: 3, iter: 100/6250, total_iter: 18851
  [Train] loss: 0.1412, score: 0.9375
epoch: 3, iter: 200/6250, total_iter: 18951
  [Train] loss: 0.1975, score: 0.9375

[Evaluation at iteration 19000]
  [Dev] loss: 0.0885, score: 0.9725
epoch: 3, iter: 300/6250, total_iter: 19051
  [Train] loss: 0.0823, score: 0.9375
epoch: 3, iter: 400/6250, total_iter: 19151
  [Train] loss: 0.2086, score: 0.9375
epoch: 3, iter: 500/6250, total_iter: 19251
  [Train] loss: 0.0261, score: 1.0000
epoch: 3, iter: 600/6250, total_iter: 19351
  [Train] loss: 0.2796, score: 0.9375
epoch: 3, iter: 700/6250, total_iter: 19451
  [Train] loss: 0.0524, score: 1.0000

[Evaluation at iteration 19500]
  [Dev] loss: 0.0982, score: 0.9702
epoch: 3, iter: 800/6250, total_iter: 19551
  [Train] loss: 0.0364, score: 1.0000
epoch: 3, iter: 900/6250, total_iter: 19651
  [Train] loss: 0.0253, score: 1.0000
epoch: 3, iter: 1000/6250, total_iter: 19751
  [Train] loss: 0.0304, score: 1.0000
epoch: 3, iter: 1100/6250, total_iter: 19851
  [Train] loss: 0.0800, score: 1.0000
epoch: 3, iter: 1200/6250, total_iter: 19951
  [Train] loss: 0.0636, score: 1.0000

[Evaluation at iteration 20000]
  [Dev] loss: 0.0894, score: 0.9736
  🎉 Best accuracy updated: 0.97260 --> 0.97360
epoch: 3, iter: 1300/6250, total_iter: 20051
  [Train] loss: 0.1697, score: 0.8750
epoch: 3, iter: 1400/6250, total_iter: 20151
  [Train] loss: 0.0390, score: 1.0000
epoch: 3, iter: 1500/6250, total_iter: 20251
  [Train] loss: 0.3000, score: 0.8125
epoch: 3, iter: 1600/6250, total_iter: 20351
  [Train] loss: 0.0568, score: 1.0000
epoch: 3, iter: 1700/6250, total_iter: 20451
  [Train] loss: 0.0794, score: 0.9375

[Evaluation at iteration 20500]
  [Dev] loss: 0.1032, score: 0.9704
epoch: 3, iter: 1800/6250, total_iter: 20551
  [Train] loss: 0.2613, score: 0.9375
epoch: 3, iter: 1900/6250, total_iter: 20651
  [Train] loss: 0.1014, score: 0.9375
epoch: 3, iter: 2000/6250, total_iter: 20751
  [Train] loss: 0.0252, score: 1.0000
epoch: 3, iter: 2100/6250, total_iter: 20851
  [Train] loss: 0.0338, score: 1.0000
epoch: 3, iter: 2200/6250, total_iter: 20951
  [Train] loss: 0.2728, score: 0.9375

[Evaluation at iteration 21000]
  [Dev] loss: 0.0873, score: 0.9741
  🎉 Best accuracy updated: 0.97360 --> 0.97410
epoch: 3, iter: 2300/6250, total_iter: 21051
  [Train] loss: 0.0140, score: 1.0000
epoch: 3, iter: 2400/6250, total_iter: 21151
  [Train] loss: 0.0185, score: 1.0000
epoch: 3, iter: 2500/6250, total_iter: 21251
  [Train] loss: 0.0293, score: 1.0000
epoch: 3, iter: 2600/6250, total_iter: 21351
  [Train] loss: 0.0837, score: 0.9375
epoch: 3, iter: 2700/6250, total_iter: 21451
  [Train] loss: 0.2058, score: 0.9375

[Evaluation at iteration 21500]
  [Dev] loss: 0.0851, score: 0.9757
  🎉 Best accuracy updated: 0.97410 --> 0.97570
epoch: 3, iter: 2800/6250, total_iter: 21551
  [Train] loss: 0.4149, score: 0.8750
epoch: 3, iter: 2900/6250, total_iter: 21651
  [Train] loss: 0.0538, score: 1.0000
epoch: 3, iter: 3000/6250, total_iter: 21751
  [Train] loss: 0.2156, score: 0.9375
epoch: 3, iter: 3100/6250, total_iter: 21851
  [Train] loss: 0.0127, score: 1.0000
epoch: 3, iter: 3200/6250, total_iter: 21951
  [Train] loss: 0.0954, score: 0.9375

[Evaluation at iteration 22000]
  [Dev] loss: 0.0887, score: 0.9740
epoch: 3, iter: 3300/6250, total_iter: 22051
  [Train] loss: 0.0911, score: 0.9375
epoch: 3, iter: 3400/6250, total_iter: 22151
  [Train] loss: 0.0463, score: 1.0000
epoch: 3, iter: 3500/6250, total_iter: 22251
  [Train] loss: 0.1385, score: 0.9375
epoch: 3, iter: 3600/6250, total_iter: 22351
  [Train] loss: 0.0836, score: 0.9375
epoch: 3, iter: 3700/6250, total_iter: 22451
  [Train] loss: 0.0220, score: 1.0000

[Evaluation at iteration 22500]
  [Dev] loss: 0.0911, score: 0.9734
epoch: 3, iter: 3800/6250, total_iter: 22551
  [Train] loss: 0.7685, score: 0.8750
epoch: 3, iter: 3900/6250, total_iter: 22651
  [Train] loss: 0.0190, score: 1.0000
epoch: 3, iter: 4000/6250, total_iter: 22751
  [Train] loss: 0.0486, score: 1.0000
epoch: 3, iter: 4100/6250, total_iter: 22851
  [Train] loss: 0.3260, score: 0.9375
epoch: 3, iter: 4200/6250, total_iter: 22951
  [Train] loss: 0.1184, score: 1.0000

[Evaluation at iteration 23000]
  [Dev] loss: 0.0818, score: 0.9749
epoch: 3, iter: 4300/6250, total_iter: 23051
  [Train] loss: 0.0853, score: 0.9375
epoch: 3, iter: 4400/6250, total_iter: 23151
  [Train] loss: 0.1040, score: 0.9375
epoch: 3, iter: 4500/6250, total_iter: 23251
  [Train] loss: 0.4458, score: 0.8750
epoch: 3, iter: 4600/6250, total_iter: 23351
  [Train] loss: 0.0539, score: 1.0000
epoch: 3, iter: 4700/6250, total_iter: 23451
  [Train] loss: 0.0599, score: 1.0000

[Evaluation at iteration 23500]
  [Dev] loss: 0.0877, score: 0.9740
epoch: 3, iter: 4800/6250, total_iter: 23551
  [Train] loss: 0.3350, score: 0.8750
epoch: 3, iter: 4900/6250, total_iter: 23651
  [Train] loss: 0.0655, score: 1.0000
epoch: 3, iter: 5000/6250, total_iter: 23751
  [Train] loss: 0.0092, score: 1.0000
epoch: 3, iter: 5100/6250, total_iter: 23851
  [Train] loss: 0.1190, score: 0.9375
epoch: 3, iter: 5200/6250, total_iter: 23951
  [Train] loss: 0.0115, score: 1.0000

[Evaluation at iteration 24000]
  [Dev] loss: 0.0936, score: 0.9698
epoch: 3, iter: 5300/6250, total_iter: 24051
  [Train] loss: 0.0410, score: 1.0000
epoch: 3, iter: 5400/6250, total_iter: 24151
  [Train] loss: 0.2260, score: 0.9375
epoch: 3, iter: 5500/6250, total_iter: 24251
  [Train] loss: 0.0093, score: 1.0000
epoch: 3, iter: 5600/6250, total_iter: 24351
  [Train] loss: 0.0089, score: 1.0000
epoch: 3, iter: 5700/6250, total_iter: 24451
  [Train] loss: 0.0664, score: 0.9375

[Evaluation at iteration 24500]
  [Dev] loss: 0.0828, score: 0.9742
epoch: 3, iter: 5800/6250, total_iter: 24551
  [Train] loss: 0.0109, score: 1.0000
epoch: 3, iter: 5900/6250, total_iter: 24651
  [Train] loss: 0.1175, score: 1.0000
epoch: 3, iter: 6000/6250, total_iter: 24751
  [Train] loss: 0.0989, score: 0.9375
epoch: 3, iter: 6100/6250, total_iter: 24851
  [Train] loss: 0.0313, score: 1.0000
epoch: 3, iter: 6200/6250, total_iter: 24951
  [Train] loss: 0.2595, score: 0.9375

[Evaluation at iteration 25000]
  [Dev] loss: 0.0977, score: 0.9712
epoch: 4, iter: 0/6250, total_iter: 25001
  [Train] loss: 0.0822, score: 0.9375
epoch: 4, iter: 100/6250, total_iter: 25101
  [Train] loss: 0.0538, score: 1.0000
epoch: 4, iter: 200/6250, total_iter: 25201
  [Train] loss: 0.0979, score: 0.9375
epoch: 4, iter: 300/6250, total_iter: 25301
  [Train] loss: 0.7519, score: 0.9375
epoch: 4, iter: 400/6250, total_iter: 25401
  [Train] loss: 0.2085, score: 0.9375

[Evaluation at iteration 25500]
  [Dev] loss: 0.0813, score: 0.9752
epoch: 4, iter: 500/6250, total_iter: 25501
  [Train] loss: 0.0574, score: 1.0000
epoch: 4, iter: 600/6250, total_iter: 25601
  [Train] loss: 0.0756, score: 1.0000
epoch: 4, iter: 700/6250, total_iter: 25701
  [Train] loss: 0.0424, score: 1.0000
epoch: 4, iter: 800/6250, total_iter: 25801
  [Train] loss: 0.1600, score: 0.9375
epoch: 4, iter: 900/6250, total_iter: 25901
  [Train] loss: 0.0854, score: 0.9375

[Evaluation at iteration 26000]
  [Dev] loss: 0.1061, score: 0.9682
epoch: 4, iter: 1000/6250, total_iter: 26001
  [Train] loss: 0.0753, score: 0.9375
epoch: 4, iter: 1100/6250, total_iter: 26101
  [Train] loss: 0.1055, score: 0.9375
epoch: 4, iter: 1200/6250, total_iter: 26201
  [Train] loss: 0.1765, score: 0.9375
epoch: 4, iter: 1300/6250, total_iter: 26301
  [Train] loss: 0.2186, score: 0.8750
epoch: 4, iter: 1400/6250, total_iter: 26401
  [Train] loss: 0.0233, score: 1.0000

[Evaluation at iteration 26500]
  [Dev] loss: 0.0805, score: 0.9755
epoch: 4, iter: 1500/6250, total_iter: 26501
  [Train] loss: 0.0303, score: 1.0000
epoch: 4, iter: 1600/6250, total_iter: 26601
  [Train] loss: 0.1252, score: 0.9375
epoch: 4, iter: 1700/6250, total_iter: 26701
  [Train] loss: 0.6072, score: 0.8125
epoch: 4, iter: 1800/6250, total_iter: 26801
  [Train] loss: 0.0982, score: 0.9375
epoch: 4, iter: 1900/6250, total_iter: 26901
  [Train] loss: 0.2232, score: 0.8750

[Evaluation at iteration 27000]
  [Dev] loss: 0.0801, score: 0.9758
  🎉 Best accuracy updated: 0.97570 --> 0.97580
epoch: 4, iter: 2000/6250, total_iter: 27001
  [Train] loss: 0.0651, score: 1.0000
epoch: 4, iter: 2100/6250, total_iter: 27101
  [Train] loss: 0.2075, score: 0.8750
epoch: 4, iter: 2200/6250, total_iter: 27201
  [Train] loss: 0.0777, score: 1.0000
epoch: 4, iter: 2300/6250, total_iter: 27301
  [Train] loss: 0.1977, score: 0.9375
epoch: 4, iter: 2400/6250, total_iter: 27401
  [Train] loss: 0.1094, score: 0.9375

[Evaluation at iteration 27500]
  [Dev] loss: 0.0769, score: 0.9776
  🎉 Best accuracy updated: 0.97580 --> 0.97760
epoch: 4, iter: 2500/6250, total_iter: 27501
  [Train] loss: 0.0131, score: 1.0000
epoch: 4, iter: 2600/6250, total_iter: 27601
  [Train] loss: 0.2896, score: 0.9375
epoch: 4, iter: 2700/6250, total_iter: 27701
  [Train] loss: 0.0561, score: 1.0000
epoch: 4, iter: 2800/6250, total_iter: 27801
  [Train] loss: 0.3032, score: 0.8750
epoch: 4, iter: 2900/6250, total_iter: 27901
  [Train] loss: 0.0814, score: 0.9375

[Evaluation at iteration 28000]
  [Dev] loss: 0.0754, score: 0.9769
epoch: 4, iter: 3000/6250, total_iter: 28001
  [Train] loss: 0.0088, score: 1.0000
epoch: 4, iter: 3100/6250, total_iter: 28101
  [Train] loss: 0.1878, score: 0.8750
epoch: 4, iter: 3200/6250, total_iter: 28201
  [Train] loss: 0.0193, score: 1.0000
epoch: 4, iter: 3300/6250, total_iter: 28301
  [Train] loss: 0.1457, score: 0.9375
epoch: 4, iter: 3400/6250, total_iter: 28401
  [Train] loss: 0.0318, score: 1.0000

[Evaluation at iteration 28500]
  [Dev] loss: 0.0774, score: 0.9754
epoch: 4, iter: 3500/6250, total_iter: 28501
  [Train] loss: 0.3535, score: 0.8750
epoch: 4, iter: 3600/6250, total_iter: 28601
  [Train] loss: 0.3503, score: 0.8125
epoch: 4, iter: 3700/6250, total_iter: 28701
  [Train] loss: 0.0031, score: 1.0000
epoch: 4, iter: 3800/6250, total_iter: 28801
  [Train] loss: 0.0127, score: 1.0000
epoch: 4, iter: 3900/6250, total_iter: 28901
  [Train] loss: 0.0529, score: 1.0000

[Evaluation at iteration 29000]
  [Dev] loss: 0.0781, score: 0.9770
epoch: 4, iter: 4000/6250, total_iter: 29001
  [Train] loss: 0.0436, score: 1.0000
epoch: 4, iter: 4100/6250, total_iter: 29101
  [Train] loss: 0.0616, score: 0.9375
epoch: 4, iter: 4200/6250, total_iter: 29201
  [Train] loss: 0.2094, score: 0.9375
epoch: 4, iter: 4300/6250, total_iter: 29301
  [Train] loss: 0.3617, score: 0.8750
epoch: 4, iter: 4400/6250, total_iter: 29401
  [Train] loss: 0.0008, score: 1.0000

[Evaluation at iteration 29500]
  [Dev] loss: 0.0832, score: 0.9749
epoch: 4, iter: 4500/6250, total_iter: 29501
  [Train] loss: 0.0295, score: 1.0000
epoch: 4, iter: 4600/6250, total_iter: 29601
  [Train] loss: 0.2706, score: 0.8750
epoch: 4, iter: 4700/6250, total_iter: 29701
  [Train] loss: 0.0142, score: 1.0000
epoch: 4, iter: 4800/6250, total_iter: 29801
  [Train] loss: 0.2312, score: 0.9375
epoch: 4, iter: 4900/6250, total_iter: 29901
  [Train] loss: 0.0224, score: 1.0000

[Evaluation at iteration 30000]
  [Dev] loss: 0.0902, score: 0.9732
epoch: 4, iter: 5000/6250, total_iter: 30001
  [Train] loss: 0.2262, score: 0.8750
epoch: 4, iter: 5100/6250, total_iter: 30101
  [Train] loss: 0.0085, score: 1.0000
epoch: 4, iter: 5200/6250, total_iter: 30201
  [Train] loss: 0.0256, score: 1.0000
epoch: 4, iter: 5300/6250, total_iter: 30301
  [Train] loss: 0.2213, score: 0.9375
epoch: 4, iter: 5400/6250, total_iter: 30401
  [Train] loss: 0.0212, score: 1.0000

[Evaluation at iteration 30500]
  [Dev] loss: 0.0828, score: 0.9758
epoch: 4, iter: 5500/6250, total_iter: 30501
  [Train] loss: 0.0491, score: 1.0000
epoch: 4, iter: 5600/6250, total_iter: 30601
  [Train] loss: 0.0494, score: 1.0000
epoch: 4, iter: 5700/6250, total_iter: 30701
  [Train] loss: 0.6051, score: 0.8750
epoch: 4, iter: 5800/6250, total_iter: 30801
  [Train] loss: 0.1125, score: 0.9375
epoch: 4, iter: 5900/6250, total_iter: 30901
  [Train] loss: 0.0361, score: 1.0000

[Evaluation at iteration 31000]
  [Dev] loss: 0.0781, score: 0.9768
epoch: 4, iter: 6000/6250, total_iter: 31001
  [Train] loss: 0.0340, score: 1.0000
epoch: 4, iter: 6100/6250, total_iter: 31101
  [Train] loss: 0.0780, score: 0.9375
epoch: 4, iter: 6200/6250, total_iter: 31201
  [Train] loss: 0.2311, score: 0.9375

==================================================
Training completed! Best validation accuracy: 0.9776
==================================================
Best validation accuracy with combined augmentation: 0.9776
```

## ExponentialLR, pureCNN, gamma=0.995
```
PS C:\Users\吴羽茜\Desktop\Project1-2026\PJ1\codes> python test_train.py
epoch: 0, iter: 0/3125, total_iter: 1
  [Train] loss: 2.2991, score: 0.2500
epoch: 0, iter: 100/3125, total_iter: 101
  [Train] loss: 2.2978, score: 0.1875
epoch: 0, iter: 200/3125, total_iter: 201
  [Train] loss: 2.2778, score: 0.3750
epoch: 0, iter: 300/3125, total_iter: 301
  [Train] loss: 2.2607, score: 0.3125
epoch: 0, iter: 400/3125, total_iter: 401
  [Train] loss: 2.2162, score: 0.2500

[Evaluation at iteration 500]
  [Dev] loss: 2.1488, score: 0.3667
  🎉 Best accuracy updated: 0.00000 --> 0.36670
epoch: 0, iter: 500/3125, total_iter: 501
  [Train] loss: 2.1524, score: 0.4375
epoch: 0, iter: 600/3125, total_iter: 601
  [Train] loss: 2.0374, score: 0.6250
epoch: 0, iter: 700/3125, total_iter: 701
  [Train] loss: 1.8241, score: 0.6250
epoch: 0, iter: 800/3125, total_iter: 801
  [Train] loss: 1.4134, score: 0.6250
epoch: 0, iter: 900/3125, total_iter: 901
  [Train] loss: 1.1493, score: 0.7500

[Evaluation at iteration 1000]
  [Dev] loss: 0.9948, score: 0.7772
  🎉 Best accuracy updated: 0.36670 --> 0.77720
epoch: 0, iter: 1000/3125, total_iter: 1001
  [Train] loss: 1.2226, score: 0.7500
epoch: 0, iter: 1100/3125, total_iter: 1101
  [Train] loss: 0.7868, score: 0.9375
epoch: 0, iter: 1200/3125, total_iter: 1201
  [Train] loss: 0.6112, score: 0.8750
epoch: 0, iter: 1300/3125, total_iter: 1301
  [Train] loss: 0.9377, score: 0.6875
epoch: 0, iter: 1400/3125, total_iter: 1401
  [Train] loss: 0.6201, score: 0.7500

[Evaluation at iteration 1500]
  [Dev] loss: 0.6009, score: 0.8405
  🎉 Best accuracy updated: 0.77720 --> 0.84050
epoch: 0, iter: 1500/3125, total_iter: 1501
  [Train] loss: 0.8525, score: 0.6250
epoch: 0, iter: 1600/3125, total_iter: 1601
  [Train] loss: 0.3828, score: 0.9375
epoch: 0, iter: 1700/3125, total_iter: 1701
  [Train] loss: 0.9650, score: 0.7500
epoch: 0, iter: 1800/3125, total_iter: 1801
  [Train] loss: 0.5371, score: 0.8750
epoch: 0, iter: 1900/3125, total_iter: 1901
  [Train] loss: 0.4888, score: 0.9375

[Evaluation at iteration 2000]
  [Dev] loss: 0.4831, score: 0.8718
  🎉 Best accuracy updated: 0.84050 --> 0.87180
epoch: 0, iter: 2000/3125, total_iter: 2001
  [Train] loss: 0.5492, score: 0.8125
epoch: 0, iter: 2100/3125, total_iter: 2101
  [Train] loss: 0.4209, score: 0.8125
epoch: 0, iter: 2200/3125, total_iter: 2201
  [Train] loss: 0.1666, score: 0.9375
epoch: 0, iter: 2300/3125, total_iter: 2301
  [Train] loss: 0.2962, score: 0.9375
epoch: 0, iter: 2400/3125, total_iter: 2401
  [Train] loss: 0.2477, score: 0.9375

[Evaluation at iteration 2500]
  [Dev] loss: 0.4411, score: 0.8781
  🎉 Best accuracy updated: 0.87180 --> 0.87810
epoch: 0, iter: 2500/3125, total_iter: 2501
  [Train] loss: 0.8391, score: 0.8750
epoch: 0, iter: 2600/3125, total_iter: 2601
  [Train] loss: 0.2061, score: 0.9375
epoch: 0, iter: 2700/3125, total_iter: 2701
  [Train] loss: 0.1707, score: 1.0000
epoch: 0, iter: 2800/3125, total_iter: 2801
  [Train] loss: 0.3930, score: 0.8750
epoch: 0, iter: 2900/3125, total_iter: 2901
  [Train] loss: 0.2395, score: 0.9375

[Evaluation at iteration 3000]
  [Dev] loss: 0.4213, score: 0.8843
  🎉 Best accuracy updated: 0.87810 --> 0.88430
epoch: 0, iter: 3000/3125, total_iter: 3001
  [Train] loss: 0.2281, score: 0.9375
epoch: 0, iter: 3100/3125, total_iter: 3101
  [Train] loss: 0.2508, score: 1.0000
epoch: 1, iter: 0/3125, total_iter: 3126
  [Train] loss: 0.2172, score: 0.9375
epoch: 1, iter: 100/3125, total_iter: 3226
  [Train] loss: 0.4100, score: 0.8125
epoch: 1, iter: 200/3125, total_iter: 3326
  [Train] loss: 0.1832, score: 1.0000
epoch: 1, iter: 300/3125, total_iter: 3426
  [Train] loss: 0.2869, score: 0.8750

[Evaluation at iteration 3500]
  [Dev] loss: 0.4048, score: 0.8879
  🎉 Best accuracy updated: 0.88430 --> 0.88790
epoch: 1, iter: 400/3125, total_iter: 3526
  [Train] loss: 0.8094, score: 0.8125
epoch: 1, iter: 500/3125, total_iter: 3626
  [Train] loss: 0.2610, score: 0.9375
epoch: 1, iter: 600/3125, total_iter: 3726
  [Train] loss: 0.1661, score: 1.0000
epoch: 1, iter: 700/3125, total_iter: 3826
  [Train] loss: 0.1257, score: 1.0000
epoch: 1, iter: 800/3125, total_iter: 3926
  [Train] loss: 0.4338, score: 0.8750

[Evaluation at iteration 4000]
  [Dev] loss: 0.3963, score: 0.8883
  🎉 Best accuracy updated: 0.88790 --> 0.88830
epoch: 1, iter: 900/3125, total_iter: 4026
  [Train] loss: 0.1874, score: 0.9375
epoch: 1, iter: 1000/3125, total_iter: 4126
  [Train] loss: 0.2869, score: 0.9375
epoch: 1, iter: 1100/3125, total_iter: 4226
  [Train] loss: 0.1072, score: 1.0000
epoch: 1, iter: 1200/3125, total_iter: 4326
  [Train] loss: 0.0969, score: 1.0000
epoch: 1, iter: 1300/3125, total_iter: 4426
  [Train] loss: 0.4293, score: 0.9375

[Evaluation at iteration 4500]
  [Dev] loss: 0.3893, score: 0.8908
  🎉 Best accuracy updated: 0.88830 --> 0.89080
epoch: 1, iter: 1400/3125, total_iter: 4526
  [Train] loss: 0.3842, score: 0.8750
epoch: 1, iter: 1500/3125, total_iter: 4626
  [Train] loss: 0.5467, score: 0.8125
epoch: 1, iter: 1600/3125, total_iter: 4726
  [Train] loss: 0.4912, score: 0.7500
epoch: 1, iter: 1700/3125, total_iter: 4826
  [Train] loss: 0.1588, score: 0.9375
epoch: 1, iter: 1800/3125, total_iter: 4926
  [Train] loss: 0.3629, score: 0.8750

[Evaluation at iteration 5000]
  [Dev] loss: 0.3849, score: 0.8894
epoch: 1, iter: 1900/3125, total_iter: 5026
  [Train] loss: 0.4193, score: 0.8750
epoch: 1, iter: 2000/3125, total_iter: 5126
  [Train] loss: 0.3495, score: 0.8750
epoch: 1, iter: 2100/3125, total_iter: 5226
  [Train] loss: 0.3355, score: 0.8750
epoch: 1, iter: 2200/3125, total_iter: 5326
  [Train] loss: 0.3385, score: 0.8125
epoch: 1, iter: 2300/3125, total_iter: 5426
  [Train] loss: 0.4854, score: 0.8750

[Evaluation at iteration 5500]
  [Dev] loss: 0.3805, score: 0.8944
  🎉 Best accuracy updated: 0.89080 --> 0.89440
epoch: 1, iter: 2400/3125, total_iter: 5526
  [Train] loss: 0.7531, score: 0.8750
epoch: 1, iter: 2500/3125, total_iter: 5626
  [Train] loss: 0.2395, score: 0.9375
epoch: 1, iter: 2600/3125, total_iter: 5726
  [Train] loss: 0.0960, score: 1.0000
epoch: 1, iter: 2700/3125, total_iter: 5826
  [Train] loss: 0.1805, score: 1.0000
epoch: 1, iter: 2800/3125, total_iter: 5926
  [Train] loss: 0.0646, score: 1.0000

[Evaluation at iteration 6000]
  [Dev] loss: 0.3782, score: 0.8938
epoch: 1, iter: 2900/3125, total_iter: 6026
  [Train] loss: 0.5012, score: 0.7500
epoch: 1, iter: 3000/3125, total_iter: 6126
  [Train] loss: 0.2737, score: 0.8750
epoch: 1, iter: 3100/3125, total_iter: 6226
  [Train] loss: 0.3406, score: 0.9375
epoch: 2, iter: 0/3125, total_iter: 6251
  [Train] loss: 0.6187, score: 0.8750
epoch: 2, iter: 100/3125, total_iter: 6351
  [Train] loss: 0.4662, score: 0.8750
epoch: 2, iter: 200/3125, total_iter: 6451
  [Train] loss: 0.2290, score: 0.9375

[Evaluation at iteration 6500]
  [Dev] loss: 0.3761, score: 0.8937
epoch: 2, iter: 300/3125, total_iter: 6551
  [Train] loss: 0.1373, score: 1.0000
epoch: 2, iter: 400/3125, total_iter: 6651
  [Train] loss: 0.3624, score: 0.8750
epoch: 2, iter: 500/3125, total_iter: 6751
  [Train] loss: 0.5860, score: 0.8125
epoch: 2, iter: 600/3125, total_iter: 6851
  [Train] loss: 0.5850, score: 0.8125
epoch: 2, iter: 700/3125, total_iter: 6951
  [Train] loss: 0.5432, score: 0.8750

[Evaluation at iteration 7000]
  [Dev] loss: 0.3752, score: 0.8945
  🎉 Best accuracy updated: 0.89440 --> 0.89450
epoch: 2, iter: 800/3125, total_iter: 7051
  [Train] loss: 0.2231, score: 1.0000
epoch: 2, iter: 900/3125, total_iter: 7151
  [Train] loss: 0.4862, score: 0.8125
epoch: 2, iter: 1000/3125, total_iter: 7251
  [Train] loss: 0.3951, score: 0.9375
epoch: 2, iter: 1100/3125, total_iter: 7351
  [Train] loss: 0.9026, score: 0.8125
epoch: 2, iter: 1200/3125, total_iter: 7451
  [Train] loss: 0.6595, score: 0.8750

[Evaluation at iteration 7500]
  [Dev] loss: 0.3736, score: 0.8943
epoch: 2, iter: 1300/3125, total_iter: 7551
  [Train] loss: 0.2210, score: 0.9375
epoch: 2, iter: 1400/3125, total_iter: 7651
  [Train] loss: 0.0825, score: 1.0000
epoch: 2, iter: 1500/3125, total_iter: 7751
  [Train] loss: 0.1827, score: 0.9375
epoch: 2, iter: 1600/3125, total_iter: 7851
  [Train] loss: 0.3360, score: 0.9375
epoch: 2, iter: 1700/3125, total_iter: 7951
  [Train] loss: 1.1893, score: 0.6875

[Evaluation at iteration 8000]
  [Dev] loss: 0.3727, score: 0.8949
  🎉 Best accuracy updated: 0.89450 --> 0.89490
epoch: 2, iter: 1800/3125, total_iter: 8051
  [Train] loss: 0.3311, score: 0.8750
epoch: 2, iter: 1900/3125, total_iter: 8151
  [Train] loss: 0.2064, score: 1.0000
epoch: 2, iter: 2000/3125, total_iter: 8251
  [Train] loss: 0.2203, score: 0.9375
epoch: 2, iter: 2100/3125, total_iter: 8351
  [Train] loss: 0.2882, score: 1.0000
epoch: 2, iter: 2200/3125, total_iter: 8451
  [Train] loss: 0.3693, score: 0.9375

[Evaluation at iteration 8500]
  [Dev] loss: 0.3725, score: 0.8947
epoch: 2, iter: 2300/3125, total_iter: 8551
  [Train] loss: 0.6438, score: 0.8125
epoch: 2, iter: 2400/3125, total_iter: 8651
  [Train] loss: 0.3360, score: 0.7500
epoch: 2, iter: 2500/3125, total_iter: 8751
  [Train] loss: 0.1186, score: 1.0000
epoch: 2, iter: 2600/3125, total_iter: 8851
  [Train] loss: 0.2039, score: 0.9375
epoch: 2, iter: 2700/3125, total_iter: 8951
  [Train] loss: 0.4385, score: 0.9375

[Evaluation at iteration 9000]
  [Dev] loss: 0.3718, score: 0.8949
epoch: 2, iter: 2800/3125, total_iter: 9051
  [Train] loss: 0.4093, score: 0.8750
epoch: 2, iter: 2900/3125, total_iter: 9151
  [Train] loss: 0.2795, score: 0.9375
epoch: 2, iter: 3000/3125, total_iter: 9251
  [Train] loss: 0.8366, score: 0.8125
epoch: 2, iter: 3100/3125, total_iter: 9351
  [Train] loss: 0.6879, score: 0.9375
epoch: 3, iter: 0/3125, total_iter: 9376
  [Train] loss: 0.1672, score: 1.0000
epoch: 3, iter: 100/3125, total_iter: 9476
  [Train] loss: 0.1288, score: 1.0000

[Evaluation at iteration 9500]
  [Dev] loss: 0.3716, score: 0.8949
epoch: 3, iter: 200/3125, total_iter: 9576
  [Train] loss: 0.3475, score: 0.8750
epoch: 3, iter: 300/3125, total_iter: 9676
  [Train] loss: 0.3614, score: 0.8125
epoch: 3, iter: 400/3125, total_iter: 9776
  [Train] loss: 0.2306, score: 0.9375
epoch: 3, iter: 500/3125, total_iter: 9876
  [Train] loss: 0.0613, score: 1.0000
epoch: 3, iter: 600/3125, total_iter: 9976
  [Train] loss: 0.3151, score: 0.9375

[Evaluation at iteration 10000]
  [Dev] loss: 0.3713, score: 0.8950
  🎉 Best accuracy updated: 0.89490 --> 0.89500
epoch: 3, iter: 700/3125, total_iter: 10076
  [Train] loss: 0.5399, score: 0.8750
epoch: 3, iter: 800/3125, total_iter: 10176
  [Train] loss: 0.2149, score: 0.9375
epoch: 3, iter: 900/3125, total_iter: 10276
  [Train] loss: 0.3961, score: 0.8750
epoch: 3, iter: 1000/3125, total_iter: 10376
  [Train] loss: 0.4668, score: 0.8750
epoch: 3, iter: 1100/3125, total_iter: 10476
  [Train] loss: 0.4024, score: 0.8750

[Evaluation at iteration 10500]
  [Dev] loss: 0.3710, score: 0.8946
epoch: 3, iter: 1200/3125, total_iter: 10576
  [Train] loss: 0.2597, score: 0.8750
epoch: 3, iter: 1300/3125, total_iter: 10676
  [Train] loss: 0.6777, score: 0.9375
epoch: 3, iter: 1400/3125, total_iter: 10776
  [Train] loss: 0.0863, score: 1.0000
epoch: 3, iter: 1500/3125, total_iter: 10876
  [Train] loss: 0.4114, score: 0.8125
epoch: 3, iter: 1600/3125, total_iter: 10976
  [Train] loss: 0.3209, score: 0.8750

[Evaluation at iteration 11000]
  [Dev] loss: 0.3709, score: 0.8952
  🎉 Best accuracy updated: 0.89500 --> 0.89520
epoch: 3, iter: 1700/3125, total_iter: 11076
  [Train] loss: 0.1006, score: 1.0000
epoch: 3, iter: 1800/3125, total_iter: 11176
  [Train] loss: 0.5929, score: 0.8750
epoch: 3, iter: 1900/3125, total_iter: 11276
  [Train] loss: 0.4619, score: 0.8125
epoch: 3, iter: 2000/3125, total_iter: 11376
  [Train] loss: 0.4715, score: 0.8750
epoch: 3, iter: 2100/3125, total_iter: 11476
  [Train] loss: 0.4228, score: 0.8125

[Evaluation at iteration 11500]
  [Dev] loss: 0.3708, score: 0.8952
epoch: 3, iter: 2200/3125, total_iter: 11576
  [Train] loss: 0.6129, score: 0.8125
epoch: 3, iter: 2300/3125, total_iter: 11676
  [Train] loss: 0.0971, score: 1.0000
epoch: 3, iter: 2400/3125, total_iter: 11776
  [Train] loss: 0.5368, score: 0.8750
epoch: 3, iter: 2500/3125, total_iter: 11876
  [Train] loss: 0.4226, score: 0.9375
epoch: 3, iter: 2600/3125, total_iter: 11976
  [Train] loss: 0.4339, score: 0.8125

[Evaluation at iteration 12000]
  [Dev] loss: 0.3705, score: 0.8950
epoch: 3, iter: 2700/3125, total_iter: 12076
  [Train] loss: 0.2939, score: 0.8750
epoch: 3, iter: 2800/3125, total_iter: 12176
  [Train] loss: 0.5042, score: 0.8125
epoch: 3, iter: 2900/3125, total_iter: 12276
  [Train] loss: 0.2888, score: 0.9375
epoch: 3, iter: 3000/3125, total_iter: 12376
  [Train] loss: 0.4054, score: 0.8750
epoch: 3, iter: 3100/3125, total_iter: 12476
  [Train] loss: 0.5153, score: 0.8125

[Evaluation at iteration 12500]
  [Dev] loss: 0.3705, score: 0.8950
epoch: 4, iter: 0/3125, total_iter: 12501
  [Train] loss: 0.3824, score: 0.9375
epoch: 4, iter: 100/3125, total_iter: 12601
  [Train] loss: 0.5886, score: 0.8750
epoch: 4, iter: 200/3125, total_iter: 12701
  [Train] loss: 0.3083, score: 0.9375
epoch: 4, iter: 300/3125, total_iter: 12801
  [Train] loss: 0.8096, score: 0.8125
epoch: 4, iter: 400/3125, total_iter: 12901
  [Train] loss: 0.4226, score: 0.9375

[Evaluation at iteration 13000]
  [Dev] loss: 0.3704, score: 0.8949
epoch: 4, iter: 500/3125, total_iter: 13001
  [Train] loss: 0.2039, score: 0.8750
epoch: 4, iter: 600/3125, total_iter: 13101
  [Train] loss: 0.4489, score: 0.8750
epoch: 4, iter: 700/3125, total_iter: 13201
  [Train] loss: 0.3121, score: 0.8750
epoch: 4, iter: 800/3125, total_iter: 13301
  [Train] loss: 0.2156, score: 0.9375
epoch: 4, iter: 900/3125, total_iter: 13401
  [Train] loss: 0.1228, score: 1.0000

[Evaluation at iteration 13500]
  [Dev] loss: 0.3704, score: 0.8951
epoch: 4, iter: 1000/3125, total_iter: 13501
  [Train] loss: 0.4188, score: 0.8125
epoch: 4, iter: 1100/3125, total_iter: 13601
  [Train] loss: 0.2177, score: 1.0000
epoch: 4, iter: 1200/3125, total_iter: 13701
  [Train] loss: 0.6884, score: 0.8750
epoch: 4, iter: 1300/3125, total_iter: 13801
  [Train] loss: 0.3134, score: 0.9375
epoch: 4, iter: 1400/3125, total_iter: 13901
  [Train] loss: 0.5105, score: 0.8125

[Evaluation at iteration 14000]
  [Dev] loss: 0.3703, score: 0.8951
epoch: 4, iter: 1500/3125, total_iter: 14001
  [Train] loss: 0.2409, score: 0.9375
epoch: 4, iter: 1600/3125, total_iter: 14101
  [Train] loss: 0.2250, score: 0.9375
epoch: 4, iter: 1700/3125, total_iter: 14201
  [Train] loss: 0.3439, score: 0.8750
epoch: 4, iter: 1800/3125, total_iter: 14301
  [Train] loss: 0.1770, score: 1.0000
epoch: 4, iter: 1900/3125, total_iter: 14401
  [Train] loss: 0.0559, score: 1.0000

[Evaluation at iteration 14500]
  [Dev] loss: 0.3703, score: 0.8950
epoch: 4, iter: 2000/3125, total_iter: 14501
  [Train] loss: 0.2649, score: 0.8750
epoch: 4, iter: 2100/3125, total_iter: 14601
  [Train] loss: 0.2144, score: 0.9375
epoch: 4, iter: 2200/3125, total_iter: 14701
  [Train] loss: 0.2804, score: 0.9375
epoch: 4, iter: 2300/3125, total_iter: 14801
  [Train] loss: 0.4822, score: 0.8750
epoch: 4, iter: 2400/3125, total_iter: 14901
  [Train] loss: 0.1766, score: 1.0000

[Evaluation at iteration 15000]
  [Dev] loss: 0.3703, score: 0.8948
epoch: 4, iter: 2500/3125, total_iter: 15001
  [Train] loss: 0.1981, score: 0.8750
epoch: 4, iter: 2600/3125, total_iter: 15101
  [Train] loss: 0.3787, score: 0.8750
epoch: 4, iter: 2700/3125, total_iter: 15201
  [Train] loss: 0.4268, score: 0.8125
epoch: 4, iter: 2800/3125, total_iter: 15301
  [Train] loss: 0.4394, score: 0.8125
epoch: 4, iter: 2900/3125, total_iter: 15401
  [Train] loss: 0.6488, score: 0.8125

[Evaluation at iteration 15500]
  [Dev] loss: 0.3703, score: 0.8949
epoch: 4, iter: 3000/3125, total_iter: 15501
  [Train] loss: 0.4687, score: 0.8125
epoch: 4, iter: 3100/3125, total_iter: 15601
  [Train] loss: 0.3070, score: 0.8750

==================================================
Training completed! Best validation accuracy: 0.8952
==================================================
```


## ExponentialLR, pureCNN, gamma=0.999
```
PS C:\Users\吴羽茜\Desktop\Project1-2026\PJ1\codes> python test_train.py
epoch: 0, iter: 0/3125, total_iter: 1
  [Train] loss: 2.2991, score: 0.2500
epoch: 0, iter: 100/3125, total_iter: 101
  [Train] loss: 2.2976, score: 0.1875
epoch: 0, iter: 200/3125, total_iter: 201
  [Train] loss: 2.2761, score: 0.3750
epoch: 0, iter: 300/3125, total_iter: 301
  [Train] loss: 2.2553, score: 0.3750
epoch: 0, iter: 400/3125, total_iter: 401
  [Train] loss: 2.1952, score: 0.2500

[Evaluation at iteration 500]
  [Dev] loss: 2.0848, score: 0.3945
  🎉 Best accuracy updated: 0.00000 --> 0.39450
epoch: 0, iter: 500/3125, total_iter: 501
  [Train] loss: 2.0874, score: 0.5000
epoch: 0, iter: 600/3125, total_iter: 601
  [Train] loss: 1.8464, score: 0.6250
epoch: 0, iter: 700/3125, total_iter: 701
  [Train] loss: 1.5056, score: 0.8125
epoch: 0, iter: 800/3125, total_iter: 801
  [Train] loss: 1.0241, score: 0.6875
epoch: 0, iter: 900/3125, total_iter: 901
  [Train] loss: 0.6878, score: 0.8125

[Evaluation at iteration 1000]
  [Dev] loss: 0.6842, score: 0.8278
  🎉 Best accuracy updated: 0.39450 --> 0.82780
epoch: 0, iter: 1000/3125, total_iter: 1001
  [Train] loss: 0.9558, score: 0.6875
epoch: 0, iter: 1100/3125, total_iter: 1101
  [Train] loss: 0.5582, score: 0.8750
epoch: 0, iter: 1200/3125, total_iter: 1201
  [Train] loss: 0.4932, score: 0.8750
epoch: 0, iter: 1300/3125, total_iter: 1301
  [Train] loss: 0.7289, score: 0.7500
epoch: 0, iter: 1400/3125, total_iter: 1401
  [Train] loss: 0.4698, score: 0.8125

[Evaluation at iteration 1500]
  [Dev] loss: 0.4681, score: 0.8687
  🎉 Best accuracy updated: 0.82780 --> 0.86870
epoch: 0, iter: 1500/3125, total_iter: 1501
  [Train] loss: 0.7501, score: 0.7500
epoch: 0, iter: 1600/3125, total_iter: 1601
  [Train] loss: 0.2772, score: 1.0000
epoch: 0, iter: 1700/3125, total_iter: 1701
  [Train] loss: 0.8052, score: 0.7500
epoch: 0, iter: 1800/3125, total_iter: 1801
  [Train] loss: 0.4261, score: 0.9375
epoch: 0, iter: 1900/3125, total_iter: 1901
  [Train] loss: 0.4082, score: 0.9375

[Evaluation at iteration 2000]
  [Dev] loss: 0.3899, score: 0.8927
  🎉 Best accuracy updated: 0.86870 --> 0.89270
epoch: 0, iter: 2000/3125, total_iter: 2001
  [Train] loss: 0.3997, score: 0.8125
epoch: 0, iter: 2100/3125, total_iter: 2101
  [Train] loss: 0.4147, score: 0.7500
epoch: 0, iter: 2200/3125, total_iter: 2201
  [Train] loss: 0.1108, score: 0.9375
epoch: 0, iter: 2300/3125, total_iter: 2301
  [Train] loss: 0.2664, score: 0.8750
epoch: 0, iter: 2400/3125, total_iter: 2401
  [Train] loss: 0.2162, score: 0.9375

[Evaluation at iteration 2500]
  [Dev] loss: 0.3650, score: 0.8945
  🎉 Best accuracy updated: 0.89270 --> 0.89450
epoch: 0, iter: 2500/3125, total_iter: 2501
  [Train] loss: 0.9243, score: 0.8125
epoch: 0, iter: 2600/3125, total_iter: 2601
  [Train] loss: 0.1179, score: 1.0000
epoch: 0, iter: 2700/3125, total_iter: 2701
  [Train] loss: 0.1200, score: 1.0000
epoch: 0, iter: 2800/3125, total_iter: 2801
  [Train] loss: 0.2504, score: 0.9375
epoch: 0, iter: 2900/3125, total_iter: 2901
  [Train] loss: 0.1082, score: 1.0000

[Evaluation at iteration 3000]
  [Dev] loss: 0.3481, score: 0.9003
  🎉 Best accuracy updated: 0.89450 --> 0.90030
epoch: 0, iter: 3000/3125, total_iter: 3001
  [Train] loss: 0.1401, score: 1.0000
epoch: 0, iter: 3100/3125, total_iter: 3101
  [Train] loss: 0.1927, score: 0.8750
epoch: 1, iter: 0/3125, total_iter: 3126
  [Train] loss: 0.1529, score: 0.9375
epoch: 1, iter: 100/3125, total_iter: 3226
  [Train] loss: 0.2772, score: 0.8750
epoch: 1, iter: 200/3125, total_iter: 3326
  [Train] loss: 0.1028, score: 1.0000
epoch: 1, iter: 300/3125, total_iter: 3426
  [Train] loss: 0.2340, score: 0.8750

[Evaluation at iteration 3500]
  [Dev] loss: 0.3393, score: 0.9032
  🎉 Best accuracy updated: 0.90030 --> 0.90320
epoch: 1, iter: 400/3125, total_iter: 3526
  [Train] loss: 0.7916, score: 0.7500
epoch: 1, iter: 500/3125, total_iter: 3626
  [Train] loss: 0.2297, score: 0.9375
epoch: 1, iter: 600/3125, total_iter: 3726
  [Train] loss: 0.0798, score: 1.0000
epoch: 1, iter: 700/3125, total_iter: 3826
  [Train] loss: 0.0908, score: 1.0000
epoch: 1, iter: 800/3125, total_iter: 3926
  [Train] loss: 0.3462, score: 0.8750

[Evaluation at iteration 4000]
  [Dev] loss: 0.3190, score: 0.9056
  🎉 Best accuracy updated: 0.90320 --> 0.90560
epoch: 1, iter: 900/3125, total_iter: 4026
  [Train] loss: 0.1379, score: 0.9375
epoch: 1, iter: 1000/3125, total_iter: 4126
  [Train] loss: 0.2063, score: 0.9375
epoch: 1, iter: 1100/3125, total_iter: 4226
  [Train] loss: 0.0546, score: 1.0000
epoch: 1, iter: 1200/3125, total_iter: 4326
  [Train] loss: 0.0537, score: 1.0000
epoch: 1, iter: 1300/3125, total_iter: 4426
  [Train] loss: 0.4221, score: 0.9375

[Evaluation at iteration 4500]
  [Dev] loss: 0.3142, score: 0.9100
  🎉 Best accuracy updated: 0.90560 --> 0.91000
epoch: 1, iter: 1400/3125, total_iter: 4526
  [Train] loss: 0.2186, score: 0.9375
epoch: 1, iter: 1500/3125, total_iter: 4626
  [Train] loss: 0.5897, score: 0.8125
epoch: 1, iter: 1600/3125, total_iter: 4726
  [Train] loss: 0.3740, score: 0.8125
epoch: 1, iter: 1700/3125, total_iter: 4826
  [Train] loss: 0.0613, score: 1.0000
epoch: 1, iter: 1800/3125, total_iter: 4926
  [Train] loss: 0.2476, score: 0.8750

[Evaluation at iteration 5000]
  [Dev] loss: 0.2991, score: 0.9154
  🎉 Best accuracy updated: 0.91000 --> 0.91540
epoch: 1, iter: 1900/3125, total_iter: 5026
  [Train] loss: 0.3940, score: 0.8750
epoch: 1, iter: 2000/3125, total_iter: 5126
  [Train] loss: 0.2293, score: 0.9375
epoch: 1, iter: 2100/3125, total_iter: 5226
  [Train] loss: 0.1974, score: 0.8750
epoch: 1, iter: 2200/3125, total_iter: 5326
  [Train] loss: 0.2212, score: 0.8750
epoch: 1, iter: 2300/3125, total_iter: 5426
  [Train] loss: 0.4005, score: 0.9375

[Evaluation at iteration 5500]
  [Dev] loss: 0.2897, score: 0.9183
  🎉 Best accuracy updated: 0.91540 --> 0.91830
epoch: 1, iter: 2400/3125, total_iter: 5526
  [Train] loss: 0.7455, score: 0.8750
epoch: 1, iter: 2500/3125, total_iter: 5626
  [Train] loss: 0.1242, score: 0.9375
epoch: 1, iter: 2600/3125, total_iter: 5726
  [Train] loss: 0.0562, score: 1.0000
epoch: 1, iter: 2700/3125, total_iter: 5826
  [Train] loss: 0.1532, score: 0.9375
epoch: 1, iter: 2800/3125, total_iter: 5926
  [Train] loss: 0.0315, score: 1.0000

[Evaluation at iteration 6000]
  [Dev] loss: 0.2815, score: 0.9193
  🎉 Best accuracy updated: 0.91830 --> 0.91930
epoch: 1, iter: 2900/3125, total_iter: 6026
  [Train] loss: 0.3330, score: 0.8750
epoch: 1, iter: 3000/3125, total_iter: 6126
  [Train] loss: 0.2669, score: 0.8750
epoch: 1, iter: 3100/3125, total_iter: 6226
  [Train] loss: 0.1751, score: 0.9375
epoch: 2, iter: 0/3125, total_iter: 6251
  [Train] loss: 0.6512, score: 0.9375
epoch: 2, iter: 100/3125, total_iter: 6351
  [Train] loss: 0.2445, score: 0.9375
epoch: 2, iter: 200/3125, total_iter: 6451
  [Train] loss: 0.1018, score: 0.9375

[Evaluation at iteration 6500]
  [Dev] loss: 0.2709, score: 0.9239
  🎉 Best accuracy updated: 0.91930 --> 0.92390
epoch: 2, iter: 300/3125, total_iter: 6551
  [Train] loss: 0.0680, score: 1.0000
epoch: 2, iter: 400/3125, total_iter: 6651
  [Train] loss: 0.2235, score: 0.8750
epoch: 2, iter: 500/3125, total_iter: 6751
  [Train] loss: 0.4615, score: 0.8125
epoch: 2, iter: 600/3125, total_iter: 6851
  [Train] loss: 0.3420, score: 0.9375
epoch: 2, iter: 700/3125, total_iter: 6951
  [Train] loss: 0.3838, score: 0.8125

[Evaluation at iteration 7000]
  [Dev] loss: 0.2705, score: 0.9227
epoch: 2, iter: 800/3125, total_iter: 7051
  [Train] loss: 0.1363, score: 0.9375
epoch: 2, iter: 900/3125, total_iter: 7151
  [Train] loss: 0.3823, score: 0.8750
epoch: 2, iter: 1000/3125, total_iter: 7251
  [Train] loss: 0.4192, score: 0.9375
epoch: 2, iter: 1100/3125, total_iter: 7351
  [Train] loss: 0.7552, score: 0.9375
epoch: 2, iter: 1200/3125, total_iter: 7451
  [Train] loss: 0.6506, score: 0.9375

[Evaluation at iteration 7500]
  [Dev] loss: 0.2562, score: 0.9267
  🎉 Best accuracy updated: 0.92390 --> 0.92670
epoch: 2, iter: 1300/3125, total_iter: 7551
  [Train] loss: 0.1331, score: 0.9375
epoch: 2, iter: 1400/3125, total_iter: 7651
  [Train] loss: 0.0318, score: 1.0000
epoch: 2, iter: 1500/3125, total_iter: 7751
  [Train] loss: 0.1126, score: 0.9375
epoch: 2, iter: 1600/3125, total_iter: 7851
  [Train] loss: 0.2080, score: 0.8750
epoch: 2, iter: 1700/3125, total_iter: 7951
  [Train] loss: 1.4449, score: 0.7500

[Evaluation at iteration 8000]
  [Dev] loss: 0.2488, score: 0.9298
  🎉 Best accuracy updated: 0.92670 --> 0.92980
epoch: 2, iter: 1800/3125, total_iter: 8051
  [Train] loss: 0.1770, score: 0.9375
epoch: 2, iter: 1900/3125, total_iter: 8151
  [Train] loss: 0.0895, score: 1.0000
epoch: 2, iter: 2000/3125, total_iter: 8251
  [Train] loss: 0.2122, score: 0.9375
epoch: 2, iter: 2100/3125, total_iter: 8351
  [Train] loss: 0.1268, score: 1.0000
epoch: 2, iter: 2200/3125, total_iter: 8451
  [Train] loss: 0.1195, score: 0.9375

[Evaluation at iteration 8500]
  [Dev] loss: 0.2470, score: 0.9284
epoch: 2, iter: 2300/3125, total_iter: 8551
  [Train] loss: 0.3428, score: 0.8750
epoch: 2, iter: 2400/3125, total_iter: 8651
  [Train] loss: 0.2175, score: 0.8750
epoch: 2, iter: 2500/3125, total_iter: 8751
  [Train] loss: 0.0660, score: 1.0000
epoch: 2, iter: 2600/3125, total_iter: 8851
  [Train] loss: 0.0801, score: 1.0000
epoch: 2, iter: 2700/3125, total_iter: 8951
  [Train] loss: 0.1760, score: 0.9375

[Evaluation at iteration 9000]
  [Dev] loss: 0.2377, score: 0.9341
  🎉 Best accuracy updated: 0.92980 --> 0.93410
epoch: 2, iter: 2800/3125, total_iter: 9051
  [Train] loss: 0.1561, score: 0.9375
epoch: 2, iter: 2900/3125, total_iter: 9151
  [Train] loss: 0.1662, score: 0.9375
epoch: 2, iter: 3000/3125, total_iter: 9251
  [Train] loss: 0.5124, score: 0.8750
epoch: 2, iter: 3100/3125, total_iter: 9351
  [Train] loss: 0.4331, score: 0.9375
epoch: 3, iter: 0/3125, total_iter: 9376
  [Train] loss: 0.0510, score: 1.0000
epoch: 3, iter: 100/3125, total_iter: 9476
  [Train] loss: 0.0486, score: 1.0000

[Evaluation at iteration 9500]
  [Dev] loss: 0.2355, score: 0.9335
epoch: 3, iter: 200/3125, total_iter: 9576
  [Train] loss: 0.2107, score: 0.8750
epoch: 3, iter: 300/3125, total_iter: 9676
  [Train] loss: 0.2094, score: 0.8750
epoch: 3, iter: 400/3125, total_iter: 9776
  [Train] loss: 0.0654, score: 1.0000
epoch: 3, iter: 500/3125, total_iter: 9876
  [Train] loss: 0.0382, score: 1.0000
epoch: 3, iter: 600/3125, total_iter: 9976
  [Train] loss: 0.1991, score: 0.9375

[Evaluation at iteration 10000]
  [Dev] loss: 0.2300, score: 0.9348
  🎉 Best accuracy updated: 0.93410 --> 0.93480
epoch: 3, iter: 700/3125, total_iter: 10076
  [Train] loss: 0.2032, score: 0.9375
epoch: 3, iter: 800/3125, total_iter: 10176
  [Train] loss: 0.1183, score: 1.0000
epoch: 3, iter: 900/3125, total_iter: 10276
  [Train] loss: 0.2648, score: 0.8750
epoch: 3, iter: 1000/3125, total_iter: 10376
  [Train] loss: 0.2879, score: 0.9375
epoch: 3, iter: 1100/3125, total_iter: 10476
  [Train] loss: 0.1294, score: 0.9375

[Evaluation at iteration 10500]
  [Dev] loss: 0.2255, score: 0.9360
  🎉 Best accuracy updated: 0.93480 --> 0.93600
epoch: 3, iter: 1200/3125, total_iter: 10576
  [Train] loss: 0.1871, score: 0.9375
epoch: 3, iter: 1300/3125, total_iter: 10676
  [Train] loss: 0.5102, score: 0.9375
epoch: 3, iter: 1400/3125, total_iter: 10776
  [Train] loss: 0.0340, score: 1.0000
epoch: 3, iter: 1500/3125, total_iter: 10876
  [Train] loss: 0.2972, score: 0.9375
epoch: 3, iter: 1600/3125, total_iter: 10976
  [Train] loss: 0.1667, score: 0.9375

[Evaluation at iteration 11000]
  [Dev] loss: 0.2239, score: 0.9368
  🎉 Best accuracy updated: 0.93600 --> 0.93680
epoch: 3, iter: 1700/3125, total_iter: 11076
  [Train] loss: 0.0397, score: 1.0000
epoch: 3, iter: 1800/3125, total_iter: 11176
  [Train] loss: 0.2654, score: 0.8750
epoch: 3, iter: 1900/3125, total_iter: 11276
  [Train] loss: 0.2622, score: 0.9375
epoch: 3, iter: 2000/3125, total_iter: 11376
  [Train] loss: 0.4631, score: 0.8750
epoch: 3, iter: 2100/3125, total_iter: 11476
  [Train] loss: 0.2683, score: 0.8750

[Evaluation at iteration 11500]
  [Dev] loss: 0.2204, score: 0.9370
  🎉 Best accuracy updated: 0.93680 --> 0.93700
epoch: 3, iter: 2200/3125, total_iter: 11576
  [Train] loss: 0.5812, score: 0.8750
epoch: 3, iter: 2300/3125, total_iter: 11676
  [Train] loss: 0.0329, score: 1.0000
epoch: 3, iter: 2400/3125, total_iter: 11776
  [Train] loss: 0.5441, score: 0.8750
epoch: 3, iter: 2500/3125, total_iter: 11876
  [Train] loss: 0.1973, score: 0.9375
epoch: 3, iter: 2600/3125, total_iter: 11976
  [Train] loss: 0.3375, score: 0.9375

[Evaluation at iteration 12000]
  [Dev] loss: 0.2142, score: 0.9398
  🎉 Best accuracy updated: 0.93700 --> 0.93980
epoch: 3, iter: 2700/3125, total_iter: 12076
  [Train] loss: 0.1721, score: 0.9375
epoch: 3, iter: 2800/3125, total_iter: 12176
  [Train] loss: 0.3311, score: 0.8750
epoch: 3, iter: 2900/3125, total_iter: 12276
  [Train] loss: 0.2198, score: 0.9375
epoch: 3, iter: 3000/3125, total_iter: 12376
  [Train] loss: 0.2243, score: 0.9375
epoch: 3, iter: 3100/3125, total_iter: 12476
  [Train] loss: 0.1864, score: 0.8750

[Evaluation at iteration 12500]
  [Dev] loss: 0.2113, score: 0.9390
epoch: 4, iter: 0/3125, total_iter: 12501
  [Train] loss: 0.2222, score: 0.9375
epoch: 4, iter: 100/3125, total_iter: 12601
  [Train] loss: 0.5208, score: 0.8750
epoch: 4, iter: 200/3125, total_iter: 12701
  [Train] loss: 0.3756, score: 0.9375
epoch: 4, iter: 300/3125, total_iter: 12801
  [Train] loss: 0.3696, score: 0.8750
epoch: 4, iter: 400/3125, total_iter: 12901
  [Train] loss: 0.1911, score: 0.9375

[Evaluation at iteration 13000]
  [Dev] loss: 0.2138, score: 0.9378
epoch: 4, iter: 500/3125, total_iter: 13001
  [Train] loss: 0.0864, score: 1.0000
epoch: 4, iter: 600/3125, total_iter: 13101
  [Train] loss: 0.3484, score: 0.8750
epoch: 4, iter: 700/3125, total_iter: 13201
  [Train] loss: 0.0620, score: 1.0000
epoch: 4, iter: 800/3125, total_iter: 13301
  [Train] loss: 0.0852, score: 1.0000
epoch: 4, iter: 900/3125, total_iter: 13401
  [Train] loss: 0.0840, score: 1.0000

[Evaluation at iteration 13500]
  [Dev] loss: 0.2069, score: 0.9400
  🎉 Best accuracy updated: 0.93980 --> 0.94000
epoch: 4, iter: 1000/3125, total_iter: 13501
  [Train] loss: 0.1371, score: 1.0000
epoch: 4, iter: 1100/3125, total_iter: 13601
  [Train] loss: 0.0833, score: 1.0000
epoch: 4, iter: 1200/3125, total_iter: 13701
  [Train] loss: 0.3393, score: 0.8750
epoch: 4, iter: 1300/3125, total_iter: 13801
  [Train] loss: 0.0668, score: 1.0000
epoch: 4, iter: 1400/3125, total_iter: 13901
  [Train] loss: 0.3814, score: 0.9375

[Evaluation at iteration 14000]
  [Dev] loss: 0.2062, score: 0.9424
  🎉 Best accuracy updated: 0.94000 --> 0.94240
epoch: 4, iter: 1500/3125, total_iter: 14001
  [Train] loss: 0.0540, score: 1.0000
epoch: 4, iter: 1600/3125, total_iter: 14101
  [Train] loss: 0.1359, score: 1.0000
epoch: 4, iter: 1700/3125, total_iter: 14201
  [Train] loss: 0.1969, score: 0.8750
epoch: 4, iter: 1800/3125, total_iter: 14301
  [Train] loss: 0.0548, score: 1.0000
epoch: 4, iter: 1900/3125, total_iter: 14401
  [Train] loss: 0.0318, score: 1.0000

[Evaluation at iteration 14500]
  [Dev] loss: 0.2007, score: 0.9436
  🎉 Best accuracy updated: 0.94240 --> 0.94360
epoch: 4, iter: 2000/3125, total_iter: 14501
  [Train] loss: 0.1501, score: 0.9375
epoch: 4, iter: 2100/3125, total_iter: 14601
  [Train] loss: 0.0900, score: 1.0000
epoch: 4, iter: 2200/3125, total_iter: 14701
  [Train] loss: 0.0818, score: 1.0000
epoch: 4, iter: 2300/3125, total_iter: 14801
  [Train] loss: 0.2972, score: 0.8750
epoch: 4, iter: 2400/3125, total_iter: 14901
  [Train] loss: 0.0497, score: 1.0000

[Evaluation at iteration 15000]
  [Dev] loss: 0.2005, score: 0.9424
epoch: 4, iter: 2500/3125, total_iter: 15001
  [Train] loss: 0.0611, score: 1.0000
epoch: 4, iter: 2600/3125, total_iter: 15101
  [Train] loss: 0.2393, score: 0.9375
epoch: 4, iter: 2700/3125, total_iter: 15201
  [Train] loss: 0.2820, score: 0.8750
epoch: 4, iter: 2800/3125, total_iter: 15301
  [Train] loss: 0.4321, score: 0.9375
epoch: 4, iter: 2900/3125, total_iter: 15401
  [Train] loss: 0.4081, score: 0.8750

[Evaluation at iteration 15500]
  [Dev] loss: 0.1971, score: 0.9426
epoch: 4, iter: 3000/3125, total_iter: 15501
  [Train] loss: 0.3106, score: 0.8750
epoch: 4, iter: 3100/3125, total_iter: 15601
  [Train] loss: 0.1058, score: 1.0000

==================================================
Training completed! Best validation accuracy: 0.9436
==================================================
```

## MultiStepLR, pureCNN, gamma=0.8
```
PS C:\Users\吴羽茜\Desktop\Project1-2026\PJ1\codes> python test_train.py
epoch: 0, iter: 0/3125, total_iter: 1
  [Train] loss: 2.2991, score: 0.2500
epoch: 0, iter: 100/3125, total_iter: 101
  [Train] loss: 2.2975, score: 0.1875
epoch: 0, iter: 200/3125, total_iter: 201
  [Train] loss: 2.2756, score: 0.3750
epoch: 0, iter: 300/3125, total_iter: 301
  [Train] loss: 2.2538, score: 0.3750
epoch: 0, iter: 400/3125, total_iter: 401
  [Train] loss: 2.1888, score: 0.2500

[Evaluation at iteration 500]
  [Dev] loss: 2.0632, score: 0.4050
  🎉 Best accuracy updated: 0.00000 --> 0.40500
epoch: 0, iter: 500/3125, total_iter: 501
  [Train] loss: 2.0652, score: 0.5000
epoch: 0, iter: 600/3125, total_iter: 601
  [Train] loss: 1.7752, score: 0.6250
epoch: 0, iter: 700/3125, total_iter: 701
  [Train] loss: 1.4156, score: 0.8125
epoch: 0, iter: 800/3125, total_iter: 801
  [Train] loss: 0.9313, score: 0.6875
epoch: 0, iter: 900/3125, total_iter: 901
  [Train] loss: 0.6257, score: 0.8125

[Evaluation at iteration 1000]
  [Dev] loss: 0.6361, score: 0.8378
  🎉 Best accuracy updated: 0.40500 --> 0.83780
epoch: 0, iter: 1000/3125, total_iter: 1001
  [Train] loss: 0.9130, score: 0.6875
epoch: 0, iter: 1100/3125, total_iter: 1101
  [Train] loss: 0.5235, score: 0.8750
epoch: 0, iter: 1200/3125, total_iter: 1201
  [Train] loss: 0.4783, score: 0.8750
epoch: 0, iter: 1300/3125, total_iter: 1301
  [Train] loss: 0.7021, score: 0.7500
epoch: 0, iter: 1400/3125, total_iter: 1401
  [Train] loss: 0.4472, score: 0.8125

[Evaluation at iteration 1500]
  [Dev] loss: 0.4480, score: 0.8733
  🎉 Best accuracy updated: 0.83780 --> 0.87330
epoch: 0, iter: 1500/3125, total_iter: 1501
  [Train] loss: 0.7326, score: 0.8125
epoch: 0, iter: 1600/3125, total_iter: 1601
  [Train] loss: 0.2597, score: 1.0000
epoch: 0, iter: 1700/3125, total_iter: 1701
  [Train] loss: 0.7919, score: 0.7500
epoch: 0, iter: 1800/3125, total_iter: 1801
  [Train] loss: 0.4107, score: 0.9375
epoch: 0, iter: 1900/3125, total_iter: 1901
  [Train] loss: 0.3974, score: 0.9375

[Evaluation at iteration 2000]
  [Dev] loss: 0.3826, score: 0.8938
  🎉 Best accuracy updated: 0.87330 --> 0.89380
epoch: 0, iter: 2000/3125, total_iter: 2001
  [Train] loss: 0.3866, score: 0.8125
epoch: 0, iter: 2100/3125, total_iter: 2101
  [Train] loss: 0.4142, score: 0.7500
epoch: 0, iter: 2200/3125, total_iter: 2201
  [Train] loss: 0.1083, score: 0.9375
epoch: 0, iter: 2300/3125, total_iter: 2301
  [Train] loss: 0.2637, score: 0.8750
epoch: 0, iter: 2400/3125, total_iter: 2401
  [Train] loss: 0.2195, score: 0.9375

[Evaluation at iteration 2500]
  [Dev] loss: 0.3604, score: 0.8966
  🎉 Best accuracy updated: 0.89380 --> 0.89660
epoch: 0, iter: 2500/3125, total_iter: 2501
  [Train] loss: 0.9305, score: 0.8125
epoch: 0, iter: 2600/3125, total_iter: 2601
  [Train] loss: 0.1141, score: 1.0000
epoch: 0, iter: 2700/3125, total_iter: 2701
  [Train] loss: 0.1184, score: 1.0000
epoch: 0, iter: 2800/3125, total_iter: 2801
  [Train] loss: 0.2404, score: 0.9375
epoch: 0, iter: 2900/3125, total_iter: 2901
  [Train] loss: 0.1019, score: 1.0000

[Evaluation at iteration 3000]
  [Dev] loss: 0.3439, score: 0.9027
  🎉 Best accuracy updated: 0.89660 --> 0.90270
epoch: 0, iter: 3000/3125, total_iter: 3001
  [Train] loss: 0.1367, score: 1.0000
epoch: 0, iter: 3100/3125, total_iter: 3101
  [Train] loss: 0.1912, score: 0.8750
epoch: 1, iter: 0/3125, total_iter: 3126
  [Train] loss: 0.1494, score: 0.9375
epoch: 1, iter: 100/3125, total_iter: 3226
  [Train] loss: 0.2684, score: 0.8750
epoch: 1, iter: 200/3125, total_iter: 3326
  [Train] loss: 0.0986, score: 1.0000
epoch: 1, iter: 300/3125, total_iter: 3426
  [Train] loss: 0.2318, score: 0.8750

[Evaluation at iteration 3500]
  [Dev] loss: 0.3359, score: 0.9036
  🎉 Best accuracy updated: 0.90270 --> 0.90360
epoch: 1, iter: 400/3125, total_iter: 3526
  [Train] loss: 0.7883, score: 0.7500
epoch: 1, iter: 500/3125, total_iter: 3626
  [Train] loss: 0.2241, score: 0.9375
epoch: 1, iter: 600/3125, total_iter: 3726
  [Train] loss: 0.0773, score: 1.0000
epoch: 1, iter: 700/3125, total_iter: 3826
  [Train] loss: 0.0866, score: 1.0000
epoch: 1, iter: 800/3125, total_iter: 3926
  [Train] loss: 0.3443, score: 0.8750

[Evaluation at iteration 4000]
  [Dev] loss: 0.3130, score: 0.9078
  🎉 Best accuracy updated: 0.90360 --> 0.90780
epoch: 1, iter: 900/3125, total_iter: 4026
  [Train] loss: 0.1345, score: 0.9375
epoch: 1, iter: 1000/3125, total_iter: 4126
  [Train] loss: 0.2016, score: 0.9375
epoch: 1, iter: 1100/3125, total_iter: 4226
  [Train] loss: 0.0515, score: 1.0000
epoch: 1, iter: 1200/3125, total_iter: 4326
  [Train] loss: 0.0520, score: 1.0000
epoch: 1, iter: 1300/3125, total_iter: 4426
  [Train] loss: 0.4240, score: 0.8750

[Evaluation at iteration 4500]
  [Dev] loss: 0.3073, score: 0.9111
  🎉 Best accuracy updated: 0.90780 --> 0.91110
epoch: 1, iter: 1400/3125, total_iter: 4526
  [Train] loss: 0.2115, score: 0.9375
epoch: 1, iter: 1500/3125, total_iter: 4626
  [Train] loss: 0.5911, score: 0.8125
epoch: 1, iter: 1600/3125, total_iter: 4726
  [Train] loss: 0.3473, score: 0.8750
epoch: 1, iter: 1700/3125, total_iter: 4826
  [Train] loss: 0.0569, score: 1.0000
epoch: 1, iter: 1800/3125, total_iter: 4926
  [Train] loss: 0.2403, score: 0.8750

[Evaluation at iteration 5000]
  [Dev] loss: 0.2906, score: 0.9182
  🎉 Best accuracy updated: 0.91110 --> 0.91820
epoch: 1, iter: 1900/3125, total_iter: 5026
  [Train] loss: 0.3800, score: 0.8750
epoch: 1, iter: 2000/3125, total_iter: 5126
  [Train] loss: 0.2178, score: 0.9375
epoch: 1, iter: 2100/3125, total_iter: 5226
  [Train] loss: 0.1872, score: 0.8750
epoch: 1, iter: 2200/3125, total_iter: 5326
  [Train] loss: 0.2133, score: 0.8750
epoch: 1, iter: 2300/3125, total_iter: 5426
  [Train] loss: 0.3860, score: 0.9375

[Evaluation at iteration 5500]
  [Dev] loss: 0.2808, score: 0.9204
  🎉 Best accuracy updated: 0.91820 --> 0.92040
epoch: 1, iter: 2400/3125, total_iter: 5526
  [Train] loss: 0.7254, score: 0.8750
epoch: 1, iter: 2500/3125, total_iter: 5626
  [Train] loss: 0.1170, score: 0.9375
epoch: 1, iter: 2600/3125, total_iter: 5726
  [Train] loss: 0.0528, score: 1.0000
epoch: 1, iter: 2700/3125, total_iter: 5826
  [Train] loss: 0.1538, score: 0.9375
epoch: 1, iter: 2800/3125, total_iter: 5926
  [Train] loss: 0.0302, score: 1.0000

[Evaluation at iteration 6000]
  [Dev] loss: 0.2718, score: 0.9218
  🎉 Best accuracy updated: 0.92040 --> 0.92180
epoch: 1, iter: 2900/3125, total_iter: 6026
  [Train] loss: 0.3168, score: 0.8750
epoch: 1, iter: 3000/3125, total_iter: 6126
  [Train] loss: 0.2746, score: 0.8750
epoch: 1, iter: 3100/3125, total_iter: 6226
  [Train] loss: 0.1636, score: 0.9375
epoch: 2, iter: 0/3125, total_iter: 6251
  [Train] loss: 0.6499, score: 0.9375
epoch: 2, iter: 100/3125, total_iter: 6351
  [Train] loss: 0.2249, score: 0.9375
epoch: 2, iter: 200/3125, total_iter: 6451
  [Train] loss: 0.0953, score: 0.9375

[Evaluation at iteration 6500]
  [Dev] loss: 0.2605, score: 0.9256
  🎉 Best accuracy updated: 0.92180 --> 0.92560
epoch: 2, iter: 300/3125, total_iter: 6551
  [Train] loss: 0.0614, score: 1.0000
epoch: 2, iter: 400/3125, total_iter: 6651
  [Train] loss: 0.2095, score: 0.9375
epoch: 2, iter: 500/3125, total_iter: 6751
  [Train] loss: 0.4461, score: 0.8125
epoch: 2, iter: 600/3125, total_iter: 6851
  [Train] loss: 0.3237, score: 0.9375
epoch: 2, iter: 700/3125, total_iter: 6951
  [Train] loss: 0.3738, score: 0.8125

[Evaluation at iteration 7000]
  [Dev] loss: 0.2600, score: 0.9263
  🎉 Best accuracy updated: 0.92560 --> 0.92630
epoch: 2, iter: 800/3125, total_iter: 7051
  [Train] loss: 0.1353, score: 0.9375
epoch: 2, iter: 900/3125, total_iter: 7151
  [Train] loss: 0.3627, score: 0.8750
epoch: 2, iter: 1000/3125, total_iter: 7251
  [Train] loss: 0.4153, score: 0.9375
epoch: 2, iter: 1100/3125, total_iter: 7351
  [Train] loss: 0.7415, score: 0.9375
epoch: 2, iter: 1200/3125, total_iter: 7451
  [Train] loss: 0.6639, score: 0.9375

[Evaluation at iteration 7500]
  [Dev] loss: 0.2431, score: 0.9306
  🎉 Best accuracy updated: 0.92630 --> 0.93060
epoch: 2, iter: 1300/3125, total_iter: 7551
  [Train] loss: 0.1265, score: 0.9375
epoch: 2, iter: 1400/3125, total_iter: 7651
  [Train] loss: 0.0289, score: 1.0000
epoch: 2, iter: 1500/3125, total_iter: 7751
  [Train] loss: 0.1029, score: 0.9375
epoch: 2, iter: 1600/3125, total_iter: 7851
  [Train] loss: 0.1922, score: 0.9375
epoch: 2, iter: 1700/3125, total_iter: 7951
  [Train] loss: 1.4242, score: 0.7500

[Evaluation at iteration 8000]
  [Dev] loss: 0.2349, score: 0.9333
  🎉 Best accuracy updated: 0.93060 --> 0.93330
epoch: 2, iter: 1800/3125, total_iter: 8051
  [Train] loss: 0.1531, score: 0.9375
epoch: 2, iter: 1900/3125, total_iter: 8151
  [Train] loss: 0.0854, score: 1.0000
epoch: 2, iter: 2000/3125, total_iter: 8251
  [Train] loss: 0.2029, score: 0.9375
epoch: 2, iter: 2100/3125, total_iter: 8351
  [Train] loss: 0.1093, score: 1.0000
epoch: 2, iter: 2200/3125, total_iter: 8451
  [Train] loss: 0.0921, score: 0.9375

[Evaluation at iteration 8500]
  [Dev] loss: 0.2335, score: 0.9331
epoch: 2, iter: 2300/3125, total_iter: 8551
  [Train] loss: 0.3019, score: 0.9375
epoch: 2, iter: 2400/3125, total_iter: 8651
  [Train] loss: 0.2085, score: 0.8750
epoch: 2, iter: 2500/3125, total_iter: 8751
  [Train] loss: 0.0668, score: 1.0000
epoch: 2, iter: 2600/3125, total_iter: 8851
  [Train] loss: 0.0659, score: 1.0000
epoch: 2, iter: 2700/3125, total_iter: 8951
  [Train] loss: 0.1505, score: 0.9375

[Evaluation at iteration 9000]
  [Dev] loss: 0.2228, score: 0.9372
  🎉 Best accuracy updated: 0.93330 --> 0.93720
epoch: 2, iter: 2800/3125, total_iter: 9051
  [Train] loss: 0.1433, score: 0.9375
epoch: 2, iter: 2900/3125, total_iter: 9151
  [Train] loss: 0.1406, score: 0.9375
epoch: 2, iter: 3000/3125, total_iter: 9251
  [Train] loss: 0.4684, score: 0.8750
epoch: 2, iter: 3100/3125, total_iter: 9351
  [Train] loss: 0.3909, score: 0.9375
epoch: 3, iter: 0/3125, total_iter: 9376
  [Train] loss: 0.0446, score: 1.0000
epoch: 3, iter: 100/3125, total_iter: 9476
  [Train] loss: 0.0448, score: 1.0000

[Evaluation at iteration 9500]
  [Dev] loss: 0.2198, score: 0.9379
  🎉 Best accuracy updated: 0.93720 --> 0.93790
epoch: 3, iter: 200/3125, total_iter: 9576
  [Train] loss: 0.1885, score: 0.9375
epoch: 3, iter: 300/3125, total_iter: 9676
  [Train] loss: 0.1811, score: 0.8750
epoch: 3, iter: 400/3125, total_iter: 9776
  [Train] loss: 0.0630, score: 1.0000
epoch: 3, iter: 500/3125, total_iter: 9876
  [Train] loss: 0.0371, score: 1.0000
epoch: 3, iter: 600/3125, total_iter: 9976
  [Train] loss: 0.1737, score: 1.0000

[Evaluation at iteration 10000]
  [Dev] loss: 0.2148, score: 0.9382
  🎉 Best accuracy updated: 0.93790 --> 0.93820
epoch: 3, iter: 700/3125, total_iter: 10076
  [Train] loss: 0.1530, score: 0.9375
epoch: 3, iter: 800/3125, total_iter: 10176
  [Train] loss: 0.1282, score: 0.9375
epoch: 3, iter: 900/3125, total_iter: 10276
  [Train] loss: 0.2375, score: 0.9375
epoch: 3, iter: 1000/3125, total_iter: 10376
  [Train] loss: 0.2960, score: 0.8750
epoch: 3, iter: 1100/3125, total_iter: 10476
  [Train] loss: 0.1146, score: 0.9375

[Evaluation at iteration 10500]
  [Dev] loss: 0.2094, score: 0.9407
  🎉 Best accuracy updated: 0.93820 --> 0.94070
epoch: 3, iter: 1200/3125, total_iter: 10576
  [Train] loss: 0.1653, score: 0.9375
epoch: 3, iter: 1300/3125, total_iter: 10676
  [Train] loss: 0.4811, score: 0.9375
epoch: 3, iter: 1400/3125, total_iter: 10776
  [Train] loss: 0.0296, score: 1.0000
epoch: 3, iter: 1500/3125, total_iter: 10876
  [Train] loss: 0.2969, score: 0.9375
epoch: 3, iter: 1600/3125, total_iter: 10976
  [Train] loss: 0.1514, score: 0.9375

[Evaluation at iteration 11000]
  [Dev] loss: 0.2067, score: 0.9414
  🎉 Best accuracy updated: 0.94070 --> 0.94140
epoch: 3, iter: 1700/3125, total_iter: 11076
  [Train] loss: 0.0374, score: 1.0000
epoch: 3, iter: 1800/3125, total_iter: 11176
  [Train] loss: 0.2442, score: 0.9375
epoch: 3, iter: 1900/3125, total_iter: 11276
  [Train] loss: 0.2392, score: 0.9375
epoch: 3, iter: 2000/3125, total_iter: 11376
  [Train] loss: 0.4385, score: 0.9375
epoch: 3, iter: 2100/3125, total_iter: 11476
  [Train] loss: 0.2803, score: 0.8750

[Evaluation at iteration 11500]
  [Dev] loss: 0.2031, score: 0.9420
  🎉 Best accuracy updated: 0.94140 --> 0.94200
epoch: 3, iter: 2200/3125, total_iter: 11576
  [Train] loss: 0.5585, score: 0.8750
epoch: 3, iter: 2300/3125, total_iter: 11676
  [Train] loss: 0.0300, score: 1.0000
epoch: 3, iter: 2400/3125, total_iter: 11776
  [Train] loss: 0.5433, score: 0.8750
epoch: 3, iter: 2500/3125, total_iter: 11876
  [Train] loss: 0.1714, score: 0.9375
epoch: 3, iter: 2600/3125, total_iter: 11976
  [Train] loss: 0.3626, score: 0.9375

[Evaluation at iteration 12000]
  [Dev] loss: 0.1968, score: 0.9442
  🎉 Best accuracy updated: 0.94200 --> 0.94420
epoch: 3, iter: 2700/3125, total_iter: 12076
  [Train] loss: 0.1533, score: 0.9375
epoch: 3, iter: 2800/3125, total_iter: 12176
  [Train] loss: 0.3091, score: 0.9375
epoch: 3, iter: 2900/3125, total_iter: 12276
  [Train] loss: 0.2077, score: 0.9375
epoch: 3, iter: 3000/3125, total_iter: 12376
  [Train] loss: 0.1954, score: 0.8750
epoch: 3, iter: 3100/3125, total_iter: 12476
  [Train] loss: 0.1460, score: 0.9375

[Evaluation at iteration 12500]
  [Dev] loss: 0.1940, score: 0.9429
epoch: 4, iter: 0/3125, total_iter: 12501
  [Train] loss: 0.2064, score: 0.9375
epoch: 4, iter: 100/3125, total_iter: 12601
  [Train] loss: 0.5168, score: 0.8750
epoch: 4, iter: 200/3125, total_iter: 12701
  [Train] loss: 0.3649, score: 0.9375
epoch: 4, iter: 300/3125, total_iter: 12801
  [Train] loss: 0.3064, score: 0.8750
epoch: 4, iter: 400/3125, total_iter: 12901
  [Train] loss: 0.1548, score: 0.9375

[Evaluation at iteration 13000]
  [Dev] loss: 0.1977, score: 0.9403
epoch: 4, iter: 500/3125, total_iter: 13001
  [Train] loss: 0.0813, score: 1.0000
epoch: 4, iter: 600/3125, total_iter: 13101
  [Train] loss: 0.3456, score: 0.8750
epoch: 4, iter: 700/3125, total_iter: 13201
  [Train] loss: 0.0492, score: 1.0000
epoch: 4, iter: 800/3125, total_iter: 13301
  [Train] loss: 0.0716, score: 1.0000
epoch: 4, iter: 900/3125, total_iter: 13401
  [Train] loss: 0.0691, score: 1.0000

[Evaluation at iteration 13500]
  [Dev] loss: 0.1888, score: 0.9447
  🎉 Best accuracy updated: 0.94420 --> 0.94470
epoch: 4, iter: 1000/3125, total_iter: 13501
  [Train] loss: 0.1184, score: 1.0000
epoch: 4, iter: 1100/3125, total_iter: 13601
  [Train] loss: 0.0784, score: 1.0000
epoch: 4, iter: 1200/3125, total_iter: 13701
  [Train] loss: 0.3068, score: 0.8750
epoch: 4, iter: 1300/3125, total_iter: 13801
  [Train] loss: 0.0542, score: 1.0000
epoch: 4, iter: 1400/3125, total_iter: 13901
  [Train] loss: 0.3960, score: 0.9375

[Evaluation at iteration 14000]
  [Dev] loss: 0.1869, score: 0.9480
  🎉 Best accuracy updated: 0.94470 --> 0.94800
epoch: 4, iter: 1500/3125, total_iter: 14001
  [Train] loss: 0.0440, score: 1.0000
epoch: 4, iter: 1600/3125, total_iter: 14101
  [Train] loss: 0.1007, score: 1.0000
epoch: 4, iter: 1700/3125, total_iter: 14201
  [Train] loss: 0.1841, score: 0.8750
epoch: 4, iter: 1800/3125, total_iter: 14301
  [Train] loss: 0.0446, score: 1.0000
epoch: 4, iter: 1900/3125, total_iter: 14401
  [Train] loss: 0.0306, score: 1.0000

[Evaluation at iteration 14500]
  [Dev] loss: 0.1797, score: 0.9483
  🎉 Best accuracy updated: 0.94800 --> 0.94830
epoch: 4, iter: 2000/3125, total_iter: 14501
  [Train] loss: 0.1226, score: 0.9375
epoch: 4, iter: 2100/3125, total_iter: 14601
  [Train] loss: 0.0704, score: 1.0000
epoch: 4, iter: 2200/3125, total_iter: 14701
  [Train] loss: 0.0818, score: 1.0000
epoch: 4, iter: 2300/3125, total_iter: 14801
  [Train] loss: 0.2626, score: 0.8750
epoch: 4, iter: 2400/3125, total_iter: 14901
  [Train] loss: 0.0447, score: 1.0000

[Evaluation at iteration 15000]
  [Dev] loss: 0.1808, score: 0.9468
epoch: 4, iter: 2500/3125, total_iter: 15001
  [Train] loss: 0.0450, score: 1.0000
epoch: 4, iter: 2600/3125, total_iter: 15101
  [Train] loss: 0.2261, score: 0.9375
epoch: 4, iter: 2700/3125, total_iter: 15201
  [Train] loss: 0.2284, score: 0.8750
epoch: 4, iter: 2800/3125, total_iter: 15301
  [Train] loss: 0.4201, score: 0.9375
epoch: 4, iter: 2900/3125, total_iter: 15401
  [Train] loss: 0.3686, score: 0.9375

[Evaluation at iteration 15500]
  [Dev] loss: 0.1740, score: 0.9502
  🎉 Best accuracy updated: 0.94830 --> 0.95020
epoch: 4, iter: 3000/3125, total_iter: 15501
  [Train] loss: 0.3254, score: 0.8750
epoch: 4, iter: 3100/3125, total_iter: 15601
  [Train] loss: 0.0730, score: 1.0000

==================================================
Training completed! Best validation accuracy: 0.9502
==================================================
```

## MultiStepLR, combinedCNN, gamma=0.8
```
PS C:\Users\吴羽茜\Desktop\Project1-2026\PJ1\codes> python train_combined.py 
Creating augmented dataset with combined transformation (translate + rotate)...
Original training samples: 50000
Augmented training samples: 100000
epoch: 0, iter: 0/6250, total_iter: 1
  [Train] loss: 2.3021, score: 0.1250
epoch: 0, iter: 100/6250, total_iter: 101
  [Train] loss: 2.3071, score: 0.0000
epoch: 0, iter: 200/6250, total_iter: 201
  [Train] loss: 2.2950, score: 0.4375
epoch: 0, iter: 300/6250, total_iter: 301
  [Train] loss: 2.2840, score: 0.5000
epoch: 0, iter: 400/6250, total_iter: 401
  [Train] loss: 2.2857, score: 0.1250

[Evaluation at iteration 500]
  [Dev] loss: 2.2598, score: 0.3575
  🎉 Best accuracy updated: 0.00000 --> 0.35750
epoch: 0, iter: 500/6250, total_iter: 501
  [Train] loss: 2.2835, score: 0.1250
epoch: 0, iter: 600/6250, total_iter: 601
  [Train] loss: 2.2383, score: 0.3125
epoch: 0, iter: 700/6250, total_iter: 701
  [Train] loss: 2.2196, score: 0.3750
epoch: 0, iter: 800/6250, total_iter: 801
  [Train] loss: 2.1282, score: 0.3750
epoch: 0, iter: 900/6250, total_iter: 901
  [Train] loss: 2.0850, score: 0.4375

[Evaluation at iteration 1000]
  [Dev] loss: 1.5248, score: 0.7147
  🎉 Best accuracy updated: 0.35750 --> 0.71470
epoch: 0, iter: 1000/6250, total_iter: 1001
  [Train] loss: 1.6025, score: 0.5000
epoch: 0, iter: 1100/6250, total_iter: 1101
  [Train] loss: 1.1796, score: 0.6875
epoch: 0, iter: 1200/6250, total_iter: 1201
  [Train] loss: 0.9626, score: 0.8125
epoch: 0, iter: 1300/6250, total_iter: 1301
  [Train] loss: 0.5968, score: 0.8750
epoch: 0, iter: 1400/6250, total_iter: 1401
  [Train] loss: 1.3498, score: 0.6875

[Evaluation at iteration 1500]
  [Dev] loss: 0.6020, score: 0.8411
  🎉 Best accuracy updated: 0.71470 --> 0.84110
epoch: 0, iter: 1500/6250, total_iter: 1501
  [Train] loss: 0.5360, score: 0.8750
epoch: 0, iter: 1600/6250, total_iter: 1601
  [Train] loss: 1.0882, score: 0.5625
epoch: 0, iter: 1700/6250, total_iter: 1701
  [Train] loss: 0.5392, score: 0.8750
epoch: 0, iter: 1800/6250, total_iter: 1801
  [Train] loss: 0.4081, score: 0.8750
epoch: 0, iter: 1900/6250, total_iter: 1901
  [Train] loss: 0.7177, score: 0.7500

[Evaluation at iteration 2000]
  [Dev] loss: 0.4823, score: 0.8682
  🎉 Best accuracy updated: 0.84110 --> 0.86820
epoch: 0, iter: 2000/6250, total_iter: 2001
  [Train] loss: 0.6272, score: 0.8125
epoch: 0, iter: 2100/6250, total_iter: 2101
  [Train] loss: 0.8818, score: 0.7500
epoch: 0, iter: 2200/6250, total_iter: 2201
  [Train] loss: 0.7196, score: 0.7500
epoch: 0, iter: 2300/6250, total_iter: 2301
  [Train] loss: 0.6220, score: 0.7500
epoch: 0, iter: 2400/6250, total_iter: 2401
  [Train] loss: 1.1822, score: 0.6250

[Evaluation at iteration 2500]
  [Dev] loss: 0.4311, score: 0.8861
  🎉 Best accuracy updated: 0.86820 --> 0.88610
epoch: 0, iter: 2500/6250, total_iter: 2501
  [Train] loss: 0.5001, score: 0.8750
epoch: 0, iter: 2600/6250, total_iter: 2601
  [Train] loss: 0.7710, score: 0.7500
epoch: 0, iter: 2700/6250, total_iter: 2701
  [Train] loss: 0.8945, score: 0.6875
epoch: 0, iter: 2800/6250, total_iter: 2801
  [Train] loss: 0.6137, score: 0.7500
epoch: 0, iter: 2900/6250, total_iter: 2901
  [Train] loss: 0.5491, score: 0.8125

[Evaluation at iteration 3000]
  [Dev] loss: 0.4011, score: 0.8916
  🎉 Best accuracy updated: 0.88610 --> 0.89160
epoch: 0, iter: 3000/6250, total_iter: 3001
  [Train] loss: 0.6327, score: 0.7500
epoch: 0, iter: 3100/6250, total_iter: 3101
  [Train] loss: 0.4614, score: 0.8125
epoch: 0, iter: 3200/6250, total_iter: 3201
  [Train] loss: 0.4947, score: 0.8125
epoch: 0, iter: 3300/6250, total_iter: 3301
  [Train] loss: 0.6135, score: 0.6250
epoch: 0, iter: 3400/6250, total_iter: 3401
  [Train] loss: 0.5890, score: 0.8125

[Evaluation at iteration 3500]
  [Dev] loss: 0.3687, score: 0.8973
  🎉 Best accuracy updated: 0.89160 --> 0.89730
epoch: 0, iter: 3500/6250, total_iter: 3501
  [Train] loss: 0.3653, score: 0.8750
epoch: 0, iter: 3600/6250, total_iter: 3601
  [Train] loss: 0.5141, score: 0.8125
epoch: 0, iter: 3700/6250, total_iter: 3701
  [Train] loss: 0.6031, score: 0.7500
epoch: 0, iter: 3800/6250, total_iter: 3801
  [Train] loss: 0.2722, score: 0.8750
epoch: 0, iter: 3900/6250, total_iter: 3901
  [Train] loss: 0.5084, score: 0.8125

[Evaluation at iteration 4000]
  [Dev] loss: 0.3373, score: 0.9084
  🎉 Best accuracy updated: 0.89730 --> 0.90840
epoch: 0, iter: 4000/6250, total_iter: 4001
  [Train] loss: 0.7495, score: 0.7500
epoch: 0, iter: 4100/6250, total_iter: 4101
  [Train] loss: 0.6734, score: 0.8125
epoch: 0, iter: 4200/6250, total_iter: 4201
  [Train] loss: 0.4616, score: 1.0000
epoch: 0, iter: 4300/6250, total_iter: 4301
  [Train] loss: 0.2939, score: 0.9375
epoch: 0, iter: 4400/6250, total_iter: 4401
  [Train] loss: 0.4995, score: 0.8125

[Evaluation at iteration 4500]
  [Dev] loss: 0.3161, score: 0.9133
  🎉 Best accuracy updated: 0.90840 --> 0.91330
epoch: 0, iter: 4500/6250, total_iter: 4501
  [Train] loss: 0.3449, score: 0.9375
epoch: 0, iter: 4600/6250, total_iter: 4601
  [Train] loss: 0.2964, score: 0.9375
epoch: 0, iter: 4700/6250, total_iter: 4701
  [Train] loss: 0.3333, score: 0.9375
epoch: 0, iter: 4800/6250, total_iter: 4801
  [Train] loss: 0.4601, score: 0.9375
epoch: 0, iter: 4900/6250, total_iter: 4901
  [Train] loss: 0.4789, score: 0.8750

[Evaluation at iteration 5000]
  [Dev] loss: 0.2914, score: 0.9241
  🎉 Best accuracy updated: 0.91330 --> 0.92410
epoch: 0, iter: 5000/6250, total_iter: 5001
  [Train] loss: 0.3895, score: 0.9375
epoch: 0, iter: 5100/6250, total_iter: 5101
  [Train] loss: 0.5028, score: 0.8125
epoch: 0, iter: 5200/6250, total_iter: 5201
  [Train] loss: 0.4959, score: 0.7500
epoch: 0, iter: 5300/6250, total_iter: 5301
  [Train] loss: 0.7163, score: 0.7500
epoch: 0, iter: 5400/6250, total_iter: 5401
  [Train] loss: 0.5553, score: 0.8125

[Evaluation at iteration 5500]
  [Dev] loss: 0.2773, score: 0.9259
  🎉 Best accuracy updated: 0.92410 --> 0.92590
epoch: 0, iter: 5500/6250, total_iter: 5501
  [Train] loss: 0.5341, score: 0.8750
epoch: 0, iter: 5600/6250, total_iter: 5601
  [Train] loss: 1.0885, score: 0.8125
epoch: 0, iter: 5700/6250, total_iter: 5701
  [Train] loss: 0.2006, score: 1.0000
epoch: 0, iter: 5800/6250, total_iter: 5801
  [Train] loss: 0.4509, score: 0.8750
epoch: 0, iter: 5900/6250, total_iter: 5901
  [Train] loss: 0.4898, score: 0.8750

[Evaluation at iteration 6000]
  [Dev] loss: 0.2491, score: 0.9351
  🎉 Best accuracy updated: 0.92590 --> 0.93510
epoch: 0, iter: 6000/6250, total_iter: 6001
  [Train] loss: 0.2649, score: 0.9375
epoch: 0, iter: 6100/6250, total_iter: 6101
  [Train] loss: 0.2717, score: 0.9375
epoch: 0, iter: 6200/6250, total_iter: 6201
  [Train] loss: 0.7396, score: 0.8125
epoch: 1, iter: 0/6250, total_iter: 6251
  [Train] loss: 0.5648, score: 0.8750
epoch: 1, iter: 100/6250, total_iter: 6351
  [Train] loss: 0.4048, score: 0.8125
epoch: 1, iter: 200/6250, total_iter: 6451
  [Train] loss: 0.7265, score: 0.6875

[Evaluation at iteration 6500]
  [Dev] loss: 0.2302, score: 0.9392
  🎉 Best accuracy updated: 0.93510 --> 0.93920
epoch: 1, iter: 300/6250, total_iter: 6551
  [Train] loss: 0.4048, score: 0.8125
epoch: 1, iter: 400/6250, total_iter: 6651
  [Train] loss: 0.1442, score: 1.0000
epoch: 1, iter: 500/6250, total_iter: 6751
  [Train] loss: 0.3126, score: 0.8125
epoch: 1, iter: 600/6250, total_iter: 6851
  [Train] loss: 0.6283, score: 0.8125
epoch: 1, iter: 700/6250, total_iter: 6951
  [Train] loss: 0.3130, score: 0.9375

[Evaluation at iteration 7000]
  [Dev] loss: 0.2269, score: 0.9401
  🎉 Best accuracy updated: 0.93920 --> 0.94010
epoch: 1, iter: 800/6250, total_iter: 7051
  [Train] loss: 0.4716, score: 0.8750
epoch: 1, iter: 900/6250, total_iter: 7151
  [Train] loss: 0.1871, score: 0.9375
epoch: 1, iter: 1000/6250, total_iter: 7251
  [Train] loss: 0.2593, score: 0.8750
epoch: 1, iter: 1100/6250, total_iter: 7351
  [Train] loss: 0.5102, score: 0.8750
epoch: 1, iter: 1200/6250, total_iter: 7451
  [Train] loss: 0.0872, score: 1.0000

[Evaluation at iteration 7500]
  [Dev] loss: 0.2137, score: 0.9425
  🎉 Best accuracy updated: 0.94010 --> 0.94250
epoch: 1, iter: 1300/6250, total_iter: 7551
  [Train] loss: 0.0871, score: 1.0000
epoch: 1, iter: 1400/6250, total_iter: 7651
  [Train] loss: 0.6161, score: 0.9375
epoch: 1, iter: 1500/6250, total_iter: 7751
  [Train] loss: 0.2979, score: 0.8750
epoch: 1, iter: 1600/6250, total_iter: 7851
  [Train] loss: 0.2315, score: 0.9375
epoch: 1, iter: 1700/6250, total_iter: 7951
  [Train] loss: 0.5231, score: 0.9375

[Evaluation at iteration 8000]
  [Dev] loss: 0.1960, score: 0.9499
  🎉 Best accuracy updated: 0.94250 --> 0.94990
epoch: 1, iter: 1800/6250, total_iter: 8051
  [Train] loss: 0.3654, score: 0.8750
epoch: 1, iter: 1900/6250, total_iter: 8151
  [Train] loss: 0.2305, score: 0.9375
epoch: 1, iter: 2000/6250, total_iter: 8251
  [Train] loss: 0.2664, score: 0.9375
epoch: 1, iter: 2100/6250, total_iter: 8351
  [Train] loss: 0.2564, score: 0.9375
epoch: 1, iter: 2200/6250, total_iter: 8451
  [Train] loss: 0.5620, score: 0.8125

[Evaluation at iteration 8500]
  [Dev] loss: 0.1895, score: 0.9501
  🎉 Best accuracy updated: 0.94990 --> 0.95010
epoch: 1, iter: 2300/6250, total_iter: 8551
  [Train] loss: 0.0519, score: 1.0000
epoch: 1, iter: 2400/6250, total_iter: 8651
  [Train] loss: 0.2493, score: 0.9375
epoch: 1, iter: 2500/6250, total_iter: 8751
  [Train] loss: 0.1850, score: 0.9375
epoch: 1, iter: 2600/6250, total_iter: 8851
  [Train] loss: 0.2057, score: 1.0000
epoch: 1, iter: 2700/6250, total_iter: 8951
  [Train] loss: 0.1959, score: 0.9375

[Evaluation at iteration 9000]
  [Dev] loss: 0.1830, score: 0.9519
  🎉 Best accuracy updated: 0.95010 --> 0.95190
epoch: 1, iter: 2800/6250, total_iter: 9051
  [Train] loss: 0.0763, score: 1.0000
epoch: 1, iter: 2900/6250, total_iter: 9151
  [Train] loss: 0.3567, score: 0.8750
epoch: 1, iter: 3000/6250, total_iter: 9251
  [Train] loss: 0.3358, score: 0.8750
epoch: 1, iter: 3100/6250, total_iter: 9351
  [Train] loss: 0.2670, score: 0.9375
epoch: 1, iter: 3200/6250, total_iter: 9451
  [Train] loss: 0.0986, score: 1.0000

[Evaluation at iteration 9500]
  [Dev] loss: 0.1860, score: 0.9534
  🎉 Best accuracy updated: 0.95190 --> 0.95340
epoch: 1, iter: 3300/6250, total_iter: 9551
  [Train] loss: 0.1913, score: 0.9375
epoch: 1, iter: 3400/6250, total_iter: 9651
  [Train] loss: 0.7115, score: 0.8125
epoch: 1, iter: 3500/6250, total_iter: 9751
  [Train] loss: 0.1901, score: 0.9375
epoch: 1, iter: 3600/6250, total_iter: 9851
  [Train] loss: 0.3851, score: 0.9375
epoch: 1, iter: 3700/6250, total_iter: 9951
  [Train] loss: 0.2404, score: 0.8750

[Evaluation at iteration 10000]
  [Dev] loss: 0.1720, score: 0.9561
  🎉 Best accuracy updated: 0.95340 --> 0.95610
epoch: 1, iter: 3800/6250, total_iter: 10051
  [Train] loss: 0.2974, score: 0.8750
epoch: 1, iter: 3900/6250, total_iter: 10151
  [Train] loss: 0.1258, score: 0.9375
epoch: 1, iter: 4000/6250, total_iter: 10251
  [Train] loss: 0.2588, score: 0.8750
epoch: 1, iter: 4100/6250, total_iter: 10351
  [Train] loss: 0.2159, score: 0.9375
epoch: 1, iter: 4200/6250, total_iter: 10451
  [Train] loss: 0.3933, score: 0.9375

[Evaluation at iteration 10500]
  [Dev] loss: 0.1728, score: 0.9525
epoch: 1, iter: 4300/6250, total_iter: 10551
  [Train] loss: 0.1936, score: 1.0000
epoch: 1, iter: 4400/6250, total_iter: 10651
  [Train] loss: 0.2662, score: 0.9375
epoch: 1, iter: 4500/6250, total_iter: 10751
  [Train] loss: 0.3389, score: 0.8750
epoch: 1, iter: 4600/6250, total_iter: 10851
  [Train] loss: 0.1081, score: 1.0000
epoch: 1, iter: 4700/6250, total_iter: 10951
  [Train] loss: 0.1235, score: 1.0000

[Evaluation at iteration 11000]
  [Dev] loss: 0.1592, score: 0.9571
  🎉 Best accuracy updated: 0.95610 --> 0.95710
epoch: 1, iter: 4800/6250, total_iter: 11051
  [Train] loss: 0.1206, score: 1.0000
epoch: 1, iter: 4900/6250, total_iter: 11151
  [Train] loss: 0.1191, score: 1.0000
epoch: 1, iter: 5000/6250, total_iter: 11251
  [Train] loss: 0.6883, score: 0.8750
epoch: 1, iter: 5100/6250, total_iter: 11351
  [Train] loss: 0.3402, score: 0.8750
epoch: 1, iter: 5200/6250, total_iter: 11451
  [Train] loss: 0.0860, score: 1.0000

[Evaluation at iteration 11500]
  [Dev] loss: 0.1523, score: 0.9585
  🎉 Best accuracy updated: 0.95710 --> 0.95850
epoch: 1, iter: 5300/6250, total_iter: 11551
  [Train] loss: 0.1859, score: 0.9375
epoch: 1, iter: 5400/6250, total_iter: 11651
  [Train] loss: 0.1269, score: 1.0000
epoch: 1, iter: 5500/6250, total_iter: 11751
  [Train] loss: 0.4572, score: 0.8750
epoch: 1, iter: 5600/6250, total_iter: 11851
  [Train] loss: 0.2425, score: 0.8750
epoch: 1, iter: 5700/6250, total_iter: 11951
  [Train] loss: 0.2739, score: 0.9375

[Evaluation at iteration 12000]
  [Dev] loss: 0.1498, score: 0.9597
  🎉 Best accuracy updated: 0.95850 --> 0.95970
epoch: 1, iter: 5800/6250, total_iter: 12051
  [Train] loss: 0.2408, score: 0.9375
epoch: 1, iter: 5900/6250, total_iter: 12151
  [Train] loss: 0.0349, score: 1.0000
epoch: 1, iter: 6000/6250, total_iter: 12251
  [Train] loss: 0.1599, score: 0.9375
epoch: 1, iter: 6100/6250, total_iter: 12351
  [Train] loss: 0.2053, score: 0.9375
epoch: 1, iter: 6200/6250, total_iter: 12451
  [Train] loss: 0.2794, score: 0.9375

[Evaluation at iteration 12500]
  [Dev] loss: 0.1512, score: 0.9577
epoch: 2, iter: 0/6250, total_iter: 12501
  [Train] loss: 0.3256, score: 0.8750
epoch: 2, iter: 100/6250, total_iter: 12601
  [Train] loss: 0.0370, score: 1.0000
epoch: 2, iter: 200/6250, total_iter: 12701
  [Train] loss: 0.2923, score: 0.8750
epoch: 2, iter: 300/6250, total_iter: 12801
  [Train] loss: 0.5455, score: 0.9375
epoch: 2, iter: 400/6250, total_iter: 12901
  [Train] loss: 0.2967, score: 0.8750

[Evaluation at iteration 13000]
  [Dev] loss: 0.1471, score: 0.9599
  🎉 Best accuracy updated: 0.95970 --> 0.95990
epoch: 2, iter: 500/6250, total_iter: 13001
  [Train] loss: 0.0366, score: 1.0000
epoch: 2, iter: 600/6250, total_iter: 13101
  [Train] loss: 0.5772, score: 0.7500
epoch: 2, iter: 700/6250, total_iter: 13201
  [Train] loss: 0.2544, score: 0.8750
epoch: 2, iter: 800/6250, total_iter: 13301
  [Train] loss: 0.1367, score: 1.0000
epoch: 2, iter: 900/6250, total_iter: 13401
  [Train] loss: 0.4098, score: 0.7500

[Evaluation at iteration 13500]
  [Dev] loss: 0.1467, score: 0.9598
epoch: 2, iter: 1000/6250, total_iter: 13501
  [Train] loss: 0.1809, score: 0.9375
epoch: 2, iter: 1100/6250, total_iter: 13601
  [Train] loss: 0.0791, score: 1.0000
epoch: 2, iter: 1200/6250, total_iter: 13701
  [Train] loss: 0.3676, score: 0.8750
epoch: 2, iter: 1300/6250, total_iter: 13801
  [Train] loss: 0.1987, score: 0.9375
epoch: 2, iter: 1400/6250, total_iter: 13901
  [Train] loss: 0.1471, score: 1.0000

[Evaluation at iteration 14000]
  [Dev] loss: 0.1410, score: 0.9613
  🎉 Best accuracy updated: 0.95990 --> 0.96130
epoch: 2, iter: 1500/6250, total_iter: 14001
  [Train] loss: 0.2218, score: 0.9375
epoch: 2, iter: 1600/6250, total_iter: 14101
  [Train] loss: 0.2527, score: 0.8750
epoch: 2, iter: 1700/6250, total_iter: 14201
  [Train] loss: 0.2004, score: 0.9375
epoch: 2, iter: 1800/6250, total_iter: 14301
  [Train] loss: 0.0896, score: 1.0000
epoch: 2, iter: 1900/6250, total_iter: 14401
  [Train] loss: 0.1334, score: 0.9375

[Evaluation at iteration 14500]
  [Dev] loss: 0.1379, score: 0.9620
  🎉 Best accuracy updated: 0.96130 --> 0.96200
epoch: 2, iter: 2000/6250, total_iter: 14501
  [Train] loss: 0.1052, score: 1.0000
epoch: 2, iter: 2100/6250, total_iter: 14601
  [Train] loss: 0.0444, score: 1.0000
epoch: 2, iter: 2200/6250, total_iter: 14701
  [Train] loss: 0.1176, score: 0.9375
epoch: 2, iter: 2300/6250, total_iter: 14801
  [Train] loss: 0.4555, score: 0.8750
epoch: 2, iter: 2400/6250, total_iter: 14901
  [Train] loss: 0.1961, score: 0.9375

[Evaluation at iteration 15000]
  [Dev] loss: 0.1387, score: 0.9611
epoch: 2, iter: 2500/6250, total_iter: 15001
  [Train] loss: 0.0856, score: 1.0000
epoch: 2, iter: 2600/6250, total_iter: 15101
  [Train] loss: 0.0765, score: 1.0000
epoch: 2, iter: 2700/6250, total_iter: 15201
  [Train] loss: 0.0573, score: 1.0000
epoch: 2, iter: 2800/6250, total_iter: 15301
  [Train] loss: 0.0348, score: 1.0000
epoch: 2, iter: 2900/6250, total_iter: 15401
  [Train] loss: 0.3082, score: 0.9375

[Evaluation at iteration 15500]
  [Dev] loss: 0.1328, score: 0.9646
  🎉 Best accuracy updated: 0.96200 --> 0.96460
epoch: 2, iter: 3000/6250, total_iter: 15501
  [Train] loss: 0.0392, score: 1.0000
epoch: 2, iter: 3100/6250, total_iter: 15601
  [Train] loss: 0.0502, score: 1.0000
epoch: 2, iter: 3200/6250, total_iter: 15701
  [Train] loss: 0.3187, score: 0.8125
epoch: 2, iter: 3300/6250, total_iter: 15801
  [Train] loss: 0.0753, score: 1.0000
epoch: 2, iter: 3400/6250, total_iter: 15901
  [Train] loss: 0.0657, score: 1.0000

[Evaluation at iteration 16000]
  [Dev] loss: 0.1352, score: 0.9633
epoch: 2, iter: 3500/6250, total_iter: 16001
  [Train] loss: 0.1141, score: 0.9375
epoch: 2, iter: 3600/6250, total_iter: 16101
  [Train] loss: 0.0281, score: 1.0000
epoch: 2, iter: 3700/6250, total_iter: 16201
  [Train] loss: 0.2628, score: 0.9375
epoch: 2, iter: 3800/6250, total_iter: 16301
  [Train] loss: 0.0952, score: 1.0000
epoch: 2, iter: 3900/6250, total_iter: 16401
  [Train] loss: 0.0790, score: 1.0000

[Evaluation at iteration 16500]
  [Dev] loss: 0.1312, score: 0.9628
epoch: 2, iter: 4000/6250, total_iter: 16501
  [Train] loss: 0.1531, score: 1.0000
epoch: 2, iter: 4100/6250, total_iter: 16601
  [Train] loss: 0.3914, score: 0.9375
epoch: 2, iter: 4200/6250, total_iter: 16701
  [Train] loss: 0.4386, score: 0.8750
epoch: 2, iter: 4300/6250, total_iter: 16801
  [Train] loss: 0.1281, score: 0.9375
epoch: 2, iter: 4400/6250, total_iter: 16901
  [Train] loss: 0.1671, score: 0.9375

[Evaluation at iteration 17000]
  [Dev] loss: 0.1247, score: 0.9646
epoch: 2, iter: 4500/6250, total_iter: 17001
  [Train] loss: 0.0633, score: 1.0000
epoch: 2, iter: 4600/6250, total_iter: 17101
  [Train] loss: 0.0564, score: 1.0000
epoch: 2, iter: 4700/6250, total_iter: 17201
  [Train] loss: 0.0550, score: 1.0000
epoch: 2, iter: 4800/6250, total_iter: 17301
  [Train] loss: 0.1508, score: 1.0000
epoch: 2, iter: 4900/6250, total_iter: 17401
  [Train] loss: 0.0539, score: 1.0000

[Evaluation at iteration 17500]
  [Dev] loss: 0.1217, score: 0.9668
  🎉 Best accuracy updated: 0.96460 --> 0.96680
epoch: 2, iter: 5000/6250, total_iter: 17501
  [Train] loss: 0.3070, score: 0.9375
epoch: 2, iter: 5100/6250, total_iter: 17601
  [Train] loss: 0.0472, score: 1.0000
epoch: 2, iter: 5200/6250, total_iter: 17701
  [Train] loss: 0.7073, score: 0.8750
epoch: 2, iter: 5300/6250, total_iter: 17801
  [Train] loss: 0.0610, score: 1.0000
epoch: 2, iter: 5400/6250, total_iter: 17901
  [Train] loss: 0.3700, score: 0.9375

[Evaluation at iteration 18000]
  [Dev] loss: 0.1213, score: 0.9657
epoch: 2, iter: 5500/6250, total_iter: 18001
  [Train] loss: 0.1229, score: 1.0000
epoch: 2, iter: 5600/6250, total_iter: 18101
  [Train] loss: 0.2396, score: 0.8750
epoch: 2, iter: 5700/6250, total_iter: 18201
  [Train] loss: 0.0430, score: 1.0000
epoch: 2, iter: 5800/6250, total_iter: 18301
  [Train] loss: 0.0646, score: 1.0000
epoch: 2, iter: 5900/6250, total_iter: 18401
  [Train] loss: 0.4638, score: 0.8125

[Evaluation at iteration 18500]
  [Dev] loss: 0.1229, score: 0.9642
epoch: 2, iter: 6000/6250, total_iter: 18501
  [Train] loss: 0.3177, score: 0.9375
epoch: 2, iter: 6100/6250, total_iter: 18601
  [Train] loss: 0.3271, score: 0.9375
epoch: 2, iter: 6200/6250, total_iter: 18701
  [Train] loss: 0.0941, score: 1.0000
epoch: 3, iter: 0/6250, total_iter: 18751
  [Train] loss: 0.1099, score: 0.9375
epoch: 3, iter: 100/6250, total_iter: 18851
  [Train] loss: 0.2407, score: 0.9375
epoch: 3, iter: 200/6250, total_iter: 18951
  [Train] loss: 0.2356, score: 0.9375

[Evaluation at iteration 19000]
  [Dev] loss: 0.1160, score: 0.9672
  🎉 Best accuracy updated: 0.96680 --> 0.96720
epoch: 3, iter: 300/6250, total_iter: 19051
  [Train] loss: 0.1074, score: 1.0000
epoch: 3, iter: 400/6250, total_iter: 19151
  [Train] loss: 0.2157, score: 0.9375
epoch: 3, iter: 500/6250, total_iter: 19251
  [Train] loss: 0.0434, score: 1.0000
epoch: 3, iter: 600/6250, total_iter: 19351
  [Train] loss: 0.3510, score: 0.8750
epoch: 3, iter: 700/6250, total_iter: 19451
  [Train] loss: 0.2021, score: 0.8750

[Evaluation at iteration 19500]
  [Dev] loss: 0.1155, score: 0.9672
epoch: 3, iter: 800/6250, total_iter: 19551
  [Train] loss: 0.1042, score: 1.0000
epoch: 3, iter: 900/6250, total_iter: 19651
  [Train] loss: 0.0167, score: 1.0000
epoch: 3, iter: 1000/6250, total_iter: 19751
  [Train] loss: 0.0436, score: 1.0000
epoch: 3, iter: 1100/6250, total_iter: 19851
  [Train] loss: 0.0806, score: 1.0000
epoch: 3, iter: 1200/6250, total_iter: 19951
  [Train] loss: 0.1213, score: 1.0000

[Evaluation at iteration 20000]
  [Dev] loss: 0.1163, score: 0.9666
epoch: 3, iter: 1300/6250, total_iter: 20051
  [Train] loss: 0.1838, score: 0.9375
epoch: 3, iter: 1400/6250, total_iter: 20151
  [Train] loss: 0.0642, score: 1.0000
epoch: 3, iter: 1500/6250, total_iter: 20251
  [Train] loss: 0.3618, score: 0.8125
epoch: 3, iter: 1600/6250, total_iter: 20351
  [Train] loss: 0.1023, score: 1.0000
epoch: 3, iter: 1700/6250, total_iter: 20451
  [Train] loss: 0.0947, score: 0.9375

[Evaluation at iteration 20500]
  [Dev] loss: 0.1144, score: 0.9680
  🎉 Best accuracy updated: 0.96720 --> 0.96800
epoch: 3, iter: 1800/6250, total_iter: 20551
  [Train] loss: 0.2705, score: 0.9375
epoch: 3, iter: 1900/6250, total_iter: 20651
  [Train] loss: 0.0953, score: 1.0000
epoch: 3, iter: 2000/6250, total_iter: 20751
  [Train] loss: 0.0646, score: 1.0000
epoch: 3, iter: 2100/6250, total_iter: 20851
  [Train] loss: 0.0424, score: 1.0000
epoch: 3, iter: 2200/6250, total_iter: 20951
  [Train] loss: 0.2612, score: 0.9375

[Evaluation at iteration 21000]
  [Dev] loss: 0.1123, score: 0.9673
epoch: 3, iter: 2300/6250, total_iter: 21051
  [Train] loss: 0.0579, score: 1.0000
epoch: 3, iter: 2400/6250, total_iter: 21151
  [Train] loss: 0.0465, score: 1.0000
epoch: 3, iter: 2500/6250, total_iter: 21251
  [Train] loss: 0.0676, score: 0.9375
epoch: 3, iter: 2600/6250, total_iter: 21351
  [Train] loss: 0.0605, score: 1.0000
epoch: 3, iter: 2700/6250, total_iter: 21451
  [Train] loss: 0.1833, score: 0.9375

[Evaluation at iteration 21500]
  [Dev] loss: 0.1124, score: 0.9688
  🎉 Best accuracy updated: 0.96800 --> 0.96880
epoch: 3, iter: 2800/6250, total_iter: 21551
  [Train] loss: 0.4340, score: 0.8750
epoch: 3, iter: 2900/6250, total_iter: 21651
  [Train] loss: 0.0926, score: 1.0000
epoch: 3, iter: 3000/6250, total_iter: 21751
  [Train] loss: 0.2270, score: 0.8750
epoch: 3, iter: 3100/6250, total_iter: 21851
  [Train] loss: 0.0418, score: 1.0000
epoch: 3, iter: 3200/6250, total_iter: 21951
  [Train] loss: 0.0961, score: 0.9375

[Evaluation at iteration 22000]
  [Dev] loss: 0.1122, score: 0.9677
epoch: 3, iter: 3300/6250, total_iter: 22051
  [Train] loss: 0.1305, score: 0.9375
epoch: 3, iter: 3400/6250, total_iter: 22151
  [Train] loss: 0.0808, score: 1.0000
epoch: 3, iter: 3500/6250, total_iter: 22251
  [Train] loss: 0.1896, score: 0.9375
epoch: 3, iter: 3600/6250, total_iter: 22351
  [Train] loss: 0.1241, score: 0.9375
epoch: 3, iter: 3700/6250, total_iter: 22451
  [Train] loss: 0.0541, score: 1.0000

[Evaluation at iteration 22500]
  [Dev] loss: 0.1106, score: 0.9695
  🎉 Best accuracy updated: 0.96880 --> 0.96950
epoch: 3, iter: 3800/6250, total_iter: 22551
  [Train] loss: 0.6718, score: 0.8125
epoch: 3, iter: 3900/6250, total_iter: 22651
  [Train] loss: 0.0417, score: 1.0000
epoch: 3, iter: 4000/6250, total_iter: 22751
  [Train] loss: 0.0783, score: 1.0000
epoch: 3, iter: 4100/6250, total_iter: 22851
  [Train] loss: 0.4446, score: 0.9375
epoch: 3, iter: 4200/6250, total_iter: 22951
  [Train] loss: 0.1765, score: 0.9375

[Evaluation at iteration 23000]
  [Dev] loss: 0.1064, score: 0.9706
  🎉 Best accuracy updated: 0.96950 --> 0.97060
epoch: 3, iter: 4300/6250, total_iter: 23051
  [Train] loss: 0.1382, score: 0.9375
epoch: 3, iter: 4400/6250, total_iter: 23151
  [Train] loss: 0.2443, score: 0.8750
epoch: 3, iter: 4500/6250, total_iter: 23251
  [Train] loss: 0.4188, score: 0.8750
epoch: 3, iter: 4600/6250, total_iter: 23351
  [Train] loss: 0.0698, score: 1.0000
epoch: 3, iter: 4700/6250, total_iter: 23451
  [Train] loss: 0.0995, score: 1.0000

[Evaluation at iteration 23500]
  [Dev] loss: 0.1089, score: 0.9682
epoch: 3, iter: 4800/6250, total_iter: 23551
  [Train] loss: 0.4181, score: 0.8750
epoch: 3, iter: 4900/6250, total_iter: 23651
  [Train] loss: 0.1535, score: 0.9375
epoch: 3, iter: 5000/6250, total_iter: 23751
  [Train] loss: 0.0190, score: 1.0000
epoch: 3, iter: 5100/6250, total_iter: 23851
  [Train] loss: 0.2554, score: 0.8750
epoch: 3, iter: 5200/6250, total_iter: 23951
  [Train] loss: 0.0212, score: 1.0000

[Evaluation at iteration 24000]
  [Dev] loss: 0.1047, score: 0.9697
epoch: 3, iter: 5300/6250, total_iter: 24051
  [Train] loss: 0.1295, score: 0.9375
epoch: 3, iter: 5400/6250, total_iter: 24151
  [Train] loss: 0.3532, score: 0.8750
epoch: 3, iter: 5500/6250, total_iter: 24251
  [Train] loss: 0.0350, score: 1.0000
epoch: 3, iter: 5600/6250, total_iter: 24351
  [Train] loss: 0.0305, score: 1.0000
epoch: 3, iter: 5700/6250, total_iter: 24451
  [Train] loss: 0.1009, score: 0.9375

[Evaluation at iteration 24500]
  [Dev] loss: 0.1035, score: 0.9710
  🎉 Best accuracy updated: 0.97060 --> 0.97100
epoch: 3, iter: 5800/6250, total_iter: 24551
  [Train] loss: 0.0289, score: 1.0000
epoch: 3, iter: 5900/6250, total_iter: 24651
  [Train] loss: 0.2087, score: 0.8750
epoch: 3, iter: 6000/6250, total_iter: 24751
  [Train] loss: 0.1720, score: 0.9375
epoch: 3, iter: 6100/6250, total_iter: 24851
  [Train] loss: 0.1391, score: 0.9375
epoch: 3, iter: 6200/6250, total_iter: 24951
  [Train] loss: 0.2647, score: 0.9375

[Evaluation at iteration 25000]
  [Dev] loss: 0.1095, score: 0.9695
epoch: 4, iter: 0/6250, total_iter: 25001
  [Train] loss: 0.0866, score: 1.0000
epoch: 4, iter: 100/6250, total_iter: 25101
  [Train] loss: 0.0970, score: 0.9375
epoch: 4, iter: 200/6250, total_iter: 25201
  [Train] loss: 0.1484, score: 0.8750
epoch: 4, iter: 300/6250, total_iter: 25301
  [Train] loss: 0.6925, score: 0.9375
epoch: 4, iter: 400/6250, total_iter: 25401
  [Train] loss: 0.1623, score: 0.8750

[Evaluation at iteration 25500]
  [Dev] loss: 0.1010, score: 0.9707
epoch: 4, iter: 500/6250, total_iter: 25501
  [Train] loss: 0.0851, score: 1.0000
epoch: 4, iter: 600/6250, total_iter: 25601
  [Train] loss: 0.1123, score: 1.0000
epoch: 4, iter: 700/6250, total_iter: 25701
  [Train] loss: 0.1197, score: 0.9375
epoch: 4, iter: 800/6250, total_iter: 25801
  [Train] loss: 0.1121, score: 0.9375
epoch: 4, iter: 900/6250, total_iter: 25901
  [Train] loss: 0.1882, score: 0.9375

[Evaluation at iteration 26000]
  [Dev] loss: 0.1102, score: 0.9672
epoch: 4, iter: 1000/6250, total_iter: 26001
  [Train] loss: 0.1328, score: 0.9375
epoch: 4, iter: 1100/6250, total_iter: 26101
  [Train] loss: 0.1986, score: 0.9375
epoch: 4, iter: 1200/6250, total_iter: 26201
  [Train] loss: 0.2627, score: 0.8750
epoch: 4, iter: 1300/6250, total_iter: 26301
  [Train] loss: 0.2625, score: 0.8125
epoch: 4, iter: 1400/6250, total_iter: 26401
  [Train] loss: 0.0548, score: 1.0000

[Evaluation at iteration 26500]
  [Dev] loss: 0.0988, score: 0.9711
  🎉 Best accuracy updated: 0.97100 --> 0.97110
epoch: 4, iter: 1500/6250, total_iter: 26501
  [Train] loss: 0.0529, score: 1.0000
epoch: 4, iter: 1600/6250, total_iter: 26601
  [Train] loss: 0.1129, score: 0.9375
epoch: 4, iter: 1700/6250, total_iter: 26701
  [Train] loss: 0.5692, score: 0.8125
epoch: 4, iter: 1800/6250, total_iter: 26801
  [Train] loss: 0.0951, score: 1.0000
epoch: 4, iter: 1900/6250, total_iter: 26901
  [Train] loss: 0.2390, score: 0.8750

[Evaluation at iteration 27000]
  [Dev] loss: 0.1001, score: 0.9715
  🎉 Best accuracy updated: 0.97110 --> 0.97150
epoch: 4, iter: 2000/6250, total_iter: 27001
  [Train] loss: 0.1155, score: 0.9375
epoch: 4, iter: 2100/6250, total_iter: 27101
  [Train] loss: 0.2771, score: 0.8750
epoch: 4, iter: 2200/6250, total_iter: 27201
  [Train] loss: 0.1756, score: 0.9375
epoch: 4, iter: 2300/6250, total_iter: 27301
  [Train] loss: 0.3920, score: 0.8750
epoch: 4, iter: 2400/6250, total_iter: 27401
  [Train] loss: 0.1390, score: 0.9375

[Evaluation at iteration 27500]
  [Dev] loss: 0.0976, score: 0.9720
  🎉 Best accuracy updated: 0.97150 --> 0.97200
epoch: 4, iter: 2500/6250, total_iter: 27501
  [Train] loss: 0.0377, score: 1.0000
epoch: 4, iter: 2600/6250, total_iter: 27601
  [Train] loss: 0.1581, score: 0.9375
epoch: 4, iter: 2700/6250, total_iter: 27701
  [Train] loss: 0.1165, score: 0.9375
epoch: 4, iter: 2800/6250, total_iter: 27801
  [Train] loss: 0.3618, score: 0.8750
epoch: 4, iter: 2900/6250, total_iter: 27901
  [Train] loss: 0.0263, score: 1.0000

[Evaluation at iteration 28000]
  [Dev] loss: 0.0955, score: 0.9726
  🎉 Best accuracy updated: 0.97200 --> 0.97260
epoch: 4, iter: 3000/6250, total_iter: 28001
  [Train] loss: 0.0204, score: 1.0000
epoch: 4, iter: 3100/6250, total_iter: 28101
  [Train] loss: 0.2956, score: 0.8750
epoch: 4, iter: 3200/6250, total_iter: 28201
  [Train] loss: 0.0553, score: 1.0000
epoch: 4, iter: 3300/6250, total_iter: 28301
  [Train] loss: 0.1623, score: 0.9375
epoch: 4, iter: 3400/6250, total_iter: 28401
  [Train] loss: 0.0859, score: 1.0000

[Evaluation at iteration 28500]
  [Dev] loss: 0.0959, score: 0.9720
epoch: 4, iter: 3500/6250, total_iter: 28501
  [Train] loss: 0.4073, score: 0.8750
epoch: 4, iter: 3600/6250, total_iter: 28601
  [Train] loss: 0.6159, score: 0.8125
epoch: 4, iter: 3700/6250, total_iter: 28701
  [Train] loss: 0.0113, score: 1.0000
epoch: 4, iter: 3800/6250, total_iter: 28801
  [Train] loss: 0.0208, score: 1.0000
epoch: 4, iter: 3900/6250, total_iter: 28901
  [Train] loss: 0.2104, score: 0.9375

[Evaluation at iteration 29000]
  [Dev] loss: 0.0962, score: 0.9725
epoch: 4, iter: 4000/6250, total_iter: 29001
  [Train] loss: 0.0718, score: 1.0000
epoch: 4, iter: 4100/6250, total_iter: 29101
  [Train] loss: 0.0724, score: 1.0000
epoch: 4, iter: 4200/6250, total_iter: 29201
  [Train] loss: 0.2493, score: 0.9375
epoch: 4, iter: 4300/6250, total_iter: 29301
  [Train] loss: 0.3813, score: 0.8750
epoch: 4, iter: 4400/6250, total_iter: 29401
  [Train] loss: 0.0027, score: 1.0000

[Evaluation at iteration 29500]
  [Dev] loss: 0.0980, score: 0.9718
epoch: 4, iter: 4500/6250, total_iter: 29501
  [Train] loss: 0.0871, score: 0.9375
epoch: 4, iter: 4600/6250, total_iter: 29601
  [Train] loss: 0.1905, score: 0.9375
epoch: 4, iter: 4700/6250, total_iter: 29701
  [Train] loss: 0.0314, score: 1.0000
epoch: 4, iter: 4800/6250, total_iter: 29801
  [Train] loss: 0.2445, score: 0.8750
epoch: 4, iter: 4900/6250, total_iter: 29901
  [Train] loss: 0.0704, score: 1.0000

[Evaluation at iteration 30000]
  [Dev] loss: 0.1000, score: 0.9707
epoch: 4, iter: 5000/6250, total_iter: 30001
  [Train] loss: 0.3513, score: 0.8750
epoch: 4, iter: 5100/6250, total_iter: 30101
  [Train] loss: 0.0158, score: 1.0000
epoch: 4, iter: 5200/6250, total_iter: 30201
  [Train] loss: 0.0577, score: 1.0000
epoch: 4, iter: 5300/6250, total_iter: 30301
  [Train] loss: 0.2352, score: 0.9375
epoch: 4, iter: 5400/6250, total_iter: 30401
  [Train] loss: 0.0483, score: 1.0000

[Evaluation at iteration 30500]
  [Dev] loss: 0.1009, score: 0.9702
epoch: 4, iter: 5500/6250, total_iter: 30501
  [Train] loss: 0.1428, score: 0.9375
epoch: 4, iter: 5600/6250, total_iter: 30601
  [Train] loss: 0.0547, score: 1.0000
epoch: 4, iter: 5700/6250, total_iter: 30701
  [Train] loss: 0.5384, score: 0.8750
epoch: 4, iter: 5800/6250, total_iter: 30801
  [Train] loss: 0.2231, score: 0.8750
epoch: 4, iter: 5900/6250, total_iter: 30901
  [Train] loss: 0.0808, score: 1.0000

[Evaluation at iteration 31000]
  [Dev] loss: 0.0942, score: 0.9715
epoch: 4, iter: 6000/6250, total_iter: 31001
  [Train] loss: 0.0570, score: 1.0000
epoch: 4, iter: 6100/6250, total_iter: 31101
  [Train] loss: 0.0888, score: 0.9375
epoch: 4, iter: 6200/6250, total_iter: 31201
  [Train] loss: 0.3701, score: 0.9375

==================================================
Training completed! Best validation accuracy: 0.9726
==================================================
Best validation accuracy with combined augmentation: 0.9726
```
