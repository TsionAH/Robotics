# 3. The Two Papers

## 3.1 Paper 1: GenZ-ICP

**Title:** GenZ-ICP: Generalizable and Degeneracy-Robust LiDAR Odometry Using an Adaptive Weighting  
**Authors:** Daehan Lee, Hyungtae Lim, and Soohee Han  
**Publication:** IEEE Robotics and Automation Letters, Volume 10, Issue 1, January 2025, pp. 152–159.

| Field | Answer |
|---|---|
| Problem addressed | Conventional LiDAR odometry methods often rely on one geometric error metric. Point-to-point matching can be less accurate in structured environments, while point-to-plane matching can be unreliable when surface normals are estimated from irregular or noisy point clouds. These weaknesses can cause inaccurate motion estimates in different environments, especially geometrically degenerate corridors. |
| Method, in 4 to 6 steps | **S1:** Receive a LiDAR scan and transform it into the map frame using the previous pose estimate. **S2:** Establish correspondences between the current scan and the local map. **S3:** Classify correspondence pairs as planar or non-planar using the distribution of neighbouring points and local surface variation. **S4:** Apply point-to-plane residuals to planar correspondences and point-to-point residuals to non-planar correspondences. **S5:** Calculate an adaptive weight from the proportion of planar correspondences and combine the two residual types. **S6:** Solve the optimization problem, update the pose and local map, and repeat until convergence. |
| Sensors and datasets | LiDAR only. The experiments use Newer College, MulRan, KITTI Odometry, Ground-Challenge, SubT-MRS, and HILTI-Oxford datasets. |
| Metric | Relative pose error (RPE) and absolute pose error (APE) are used depending on the dataset. The KITTI benchmark reports relative translational error (RTE) as a percentage. |
| Main result, with its table and page | Table III, KITTI Odometry benchmark, reports 0.51% relative translational error for GenZ-ICP over sequences 00–10. It achieved the second-best result in this comparison, behind KISS-ICP, while outperforming the listed complete SLAM systems. |
| One limitation the authors state | The authors identify improving robustness against aggressive motion as future work. They propose extending GenZ-ICP into a LiDAR-inertial odometry framework. |
| Read in full | yes |

## 3.2 Paper 2: Point-LIO

**Title:** Point-LIO: Robust High-Bandwidth Light Detection and Ranging Inertial Odometry  
**Authors:** Dongjiao He, Wei Xu, Nan Chen, Fanze Kong, Chongjian Yuan, and Fu Zhang  
**Publication:** Advanced Intelligent Systems, 2023, Volume 5, Article 2200459.

| Field | Answer |
|---|---|
| Problem addressed | Conventional frame-based LiDAR-inertial odometry processes accumulated scans at the scan rate. This introduces motion distortion and limits the frequency of state updates. Such systems can also experience problems when rapid robot motion causes IMU measurements to saturate. |
| Method, in 4 to 6 steps | **S1:** Receive individual LiDAR points and IMU measurements with their respective sampling times. **S2:** Use a stochastic-process-augmented kinematic model to represent the robot motion and treat IMU measurements as system outputs. **S3:** Predict the system state using the motion model. **S4:** Fuse each LiDAR point with the predicted state using a tightly coupled on-manifold extended Kalman filter. **S5:** Update the state and map point by point, producing high-frequency odometry while reducing in-frame motion distortion. |
| Sensors and datasets | LiDAR and IMU. The benchmark evaluation uses 12 sequences from four public datasets: LILI, UTBM, ULHK, and LIO-SAM. |
| Metric | RMSE of average translation error for sequences with ground-truth trajectories, and end-to-end drift for sequences that start and finish at the same location. Processing time is also measured. |
| Main result, with its table and page | Table 5, journal page 15, compares RMSE in metres against FAST-LIO2 and other LiDAR-inertial methods. Point-LIO achieves the lowest RMSE in four of the five listed sequences: UTBM 8, UTBM 9, UTBM 10, and ULHK 4. Its reported values are 23.77 m, 26.35 m, 15.70 m, and 2.17 m respectively. |
| One limitation the authors state | The authors report a larger drift on the LILI 8 sequence than LILI-OM and FAST-LIO2. They explain that Point-LIO uses the same parameters across sequences, whereas LILI-OM tunes parameters for its individual sequences. This demonstrates that a single parameter configuration may not perform equally well on every dataset. |
| Read in full | yes |

## 3.3 Benchmark sequence selection

The two papers do not report results on a common benchmark sequence. GenZ-ICP evaluates the KITTI Odometry dataset, whereas Point-LIO evaluates LILI, UTBM, ULHK, and LIO-SAM sequences.

Therefore, KITTI Odometry Sequence 00 was selected for the replication experiment because it is a benchmark used by GenZ-ICP, the method implemented in this project. Point-LIO is included in the paper analysis and method comparison, but it was not experimentally replicated in this project.
