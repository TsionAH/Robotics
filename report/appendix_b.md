# Additional analysis: sensitivity study
## B.1 Objective

This experiment investigates how changing the voxel size parameter affects the performance of GenZ-ICP LiDAR odometry. Voxel size controls the spatial resolution used during point-cloud voxelization. Three configurations were evaluated: 0.4 m, 0.6 m, and 0.8 m. The original KITTI configuration uses 0.6 m as the baseline.

The purpose was to examine the effect of voxel size on trajectory accuracy and processing performance while keeping the other configuration parameters unchanged.

## B.2 Experimental setup

All three configurations were evaluated using the first 1,000 LiDAR scans from KITTI Odometry Sequence 00. The corresponding first 1,000 ground-truth poses were used for evaluation.

The configurations were:

- Experiment 1: voxel size = 0.4 m.
- Baseline: voxel size = 0.6 m.
- Experiment 2: voxel size = 0.8 m.

The ATE and RPE calculations used the same evaluation settings for all configurations. Both metrics were evaluated using SE(3) Umeyama alignment without scale correction. ATE measures global trajectory translation error, while RPE was calculated using consecutive frame pairs with a delta of one frame.

## B.3 Accuracy results

### Absolute Trajectory Error (ATE)

| Configuration | Voxel size (m) | Mean (m) | RMSE (m) | Maximum (m) |
|---|---:|---:|---:|---:|
| Experiment 1 | 0.4 | 0.610445 | 0.665714 | 1.189022 |
| Baseline | 0.6 | 0.603398 | 0.660478 | 1.171257 |
| Experiment 2 | 0.8 | 0.574725 | 0.624715 | 1.071705 |

The 0.8 m configuration achieved the lowest ATE RMSE, approximately 5.4% lower than the baseline. The 0.4 m configuration produced a slightly higher ATE RMSE than the baseline.

### Relative Pose Error (RPE)

| Configuration | Voxel size (m) | Mean (m) | RMSE (m) | Maximum (m) |
|---|---:|---:|---:|---:|
| Experiment 1 | 0.4 | 1.007943 | 1.058775 | 1.536061 |
| Baseline | 0.6 | 1.008014 | 1.058851 | 1.530644 |
| Experiment 2 | 0.8 | 1.008171 | 1.058975 | 1.538325 |

The RPE RMSE values are nearly identical across all three configurations. This indicates that changing voxel size had very little effect on the measured consecutive-frame relative translation error in this experiment.

## B.4 Processing performance

| Configuration | Voxel size (m) | Average frequency (Hz) | Average runtime (ms) |
|---|---:|---:|---:|
| Experiment 1 | 0.4 | 15 | 63 |
| Baseline | 0.6 | 18 | 55 |
| Experiment 2 | 0.8 | 21 | 48 |

The 0.8 m configuration had the highest measured processing frequency and lowest average runtime. The 0.4 m configuration was the slowest.

The baseline timing was obtained from the full-sequence run, whereas the other two timing measurements came from their 1,000-scan experiments. Therefore, runtime differences should be interpreted as indicative rather than as a perfectly controlled benchmark.

## B.5 Discussion

The results show that voxel size influenced both global trajectory error and processing performance. Among the tested configurations, 0.8 m achieved the lowest ATE RMSE and the highest measured processing frequency. The 0.4 m configuration was slower and had slightly higher ATE RMSE than the baseline.

In contrast, RPE remained almost unchanged. This suggests that the tested voxel-size changes affected global trajectory consistency more noticeably than consecutive-frame relative translation accuracy.

These results do not establish that 0.8 m is universally the best voxel size. The evaluation covered only the first 1,000 scans of KITTI Sequence 00, and the runtime measurements were not collected under fully identical run conditions. Further experiments on additional sequences and with repeated runs would be needed to establish a more general conclusion.

## B.6 Conclusion

The sensitivity study demonstrates that the voxel size parameter affects GenZ-ICP's measured performance. For the tested section of KITTI Sequence 00, the 0.8 m configuration provided the best ATE RMSE and fastest measured processing, while all three configurations produced nearly identical RPE results. This illustrates the trade-off between point-cloud resolution, trajectory accuracy, and computational performance.
