# 7. Comparison of GenZ-ICP and Point-LIO

This section compares GenZ-ICP and Point-LIO using the results and information reported in their respective papers, together with the GenZ-ICP experiment conducted in this assignment. Point-LIO was not experimentally run because the available KITTI ROS bag did not contain the IMU measurements required by the method.

## 7.1 Method Comparison

| Aspect | GenZ-ICP | Point-LIO |
|---|---|---|
| Odometry type | LiDAR odometry | LiDAR-inertial odometry |
| Required sensors | 3D LiDAR | 3D LiDAR and IMU |
| Main approach | Adaptive combination of point-to-plane and point-to-point registration errors | Point-by-point tightly coupled LiDAR-inertial estimation using an iterated error-state Kalman filter |
| Main objective | Robust LiDAR odometry in general and geometrically degenerate environments | High-bandwidth state estimation and robustness during rapid motion and IMU saturation |
| Published datasets | Newer College, MulRan, KITTI, Ground-Challenge, SubT-MRS, and Hilti-Oxford | LILI, UTBM, ULHK, and LIO-SAM benchmark sequences, together with additional motion experiments |
| Published accuracy result | 0.51% relative translational error averaged over KITTI sequences 00–10 | Evaluated using trajectory error metrics on multiple sequences; performance varies by dataset and sequence |
| Runtime | The assignment run averaged 55 ms per scan on the test laptop | The paper reports an average total processing time of approximately 20.27 ms per scan in its benchmark timing comparison |
| Hardware | Assignment experiment: Intel Core i5-1135G7, 15 GiB RAM | Benchmark platform: DJI Manifold 2-C7, Intel i7-8550U quad-core CPU, 8 GB RAM |
| Main limitation | LiDAR-only estimation can be affected by insufficient geometric constraints and accumulated drift | Requires synchronized LiDAR and IMU information; performance can vary across datasets and parameter settings |

## 7.2 Accuracy and Runtime Interpretation

The GenZ-ICP paper reports 0.51% relative translational error on KITTI sequences 00–10. In this assignment, the reproduced experiment on Sequence 00 produced an APE RMSE of 3.6199 m and an RPE RMSE of 1.2165 m.

These values should not be compared directly because the published KITTI result is a percentage-based relative translational error over multiple sequences, while the reproduced experiment reports absolute and consecutive-frame relative errors in metres.

Point-LIO was evaluated on different datasets and uses both LiDAR and IMU measurements. Its published benchmark reports an average total processing time of approximately 20.27 ms per scan. This is a result from the paper's hardware platform and should not be interpreted as a direct runtime comparison with the GenZ-ICP laptop experiment.

The two methods therefore demonstrate different design priorities. GenZ-ICP focuses on robust LiDAR registration in environments with weak geometric constraints, whereas Point-LIO uses high-rate inertial information to update the state estimate at individual LiDAR point times.

## 7.3 Parameters a User Must Tune

The GenZ-ICP KITTI configuration used in this assignment contains 11 configurable entries: three data parameters, four mapping parameters, two adaptive-threshold parameters, and two registration parameters.

For Point-LIO, the paper explicitly lists seven benchmark configuration settings: local map size, temporal downsampling ratio, spatial downsampling resolution, two ikd-Tree rebalancing thresholds, the subtree rebuilding threshold, and LiDAR measurement noise. This is a count of the benchmark settings explicitly listed in the paper, not necessarily every parameter exposed by the implementation.

| Method | Number of listed configuration parameters/settings |
|---|---:|
| GenZ-ICP | 11 |
| Point-LIO | 7 |

The number of parameters alone does not determine how difficult a method is to configure. The type of sensor, dataset characteristics, motion conditions, and interactions between parameters also affect the tuning process.

## 7.4 Failure Cases and Practical Considerations

GenZ-ICP is designed to reduce registration problems in degenerate environments, such as long corridors, by adapting the contribution of point-to-plane and point-to-point residuals. Nevertheless, LiDAR-only odometry can still accumulate drift, particularly when the available geometry provides insufficient constraints.

Point-LIO addresses different challenges by incorporating IMU measurements and updating the state at individual LiDAR point times. The paper also discusses variation in performance across benchmark sequences. For example, the use of common parameters across datasets can lead to weaker results on some sequences, illustrating the importance of dataset characteristics and parameter selection.

For this assignment, Point-LIO could not be tested on the available KITTI bag because it did not contain an IMU topic. Therefore, the Point-LIO discussion is based on the published paper rather than a direct implementation comparison.

## 7.5 Overall Comparison

GenZ-ICP and Point-LIO address LiDAR-based odometry from different perspectives. GenZ-ICP improves the robustness of geometric registration without requiring an IMU, making it suitable for LiDAR-only datasets such as the one used in this assignment. Point-LIO combines LiDAR and inertial measurements to provide high-bandwidth state estimation, particularly under rapid motion.

The experiments in this assignment demonstrate the practical execution and evaluation of GenZ-ICP. Point-LIO provides a useful comparison of a tightly coupled LiDAR-inertial approach, although a direct experimental comparison would require a dataset containing both LiDAR and IMU measurements.
