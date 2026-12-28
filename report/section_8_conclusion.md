# 8. Conclusion

This assignment examined visual and LiDAR odometry, reviewed the GenZ-ICP and Point-LIO research papers, and reproduced the GenZ-ICP LiDAR odometry pipeline using real KITTI data.

The GenZ-ICP implementation was successfully configured and executed in an Ubuntu 24.04.5 and ROS 2 Jazzy environment. The complete KITTI Odometry Sequence 00, containing 4,541 LiDAR scans, was processed. The resulting trajectory was visualized in RViz and evaluated against the ground-truth poses using the APE and RPE metrics.

The full-sequence evaluation produced an APE RMSE of 3.6199 m and an RPE RMSE of 1.2165 m for consecutive frames. These measurements provided a quantitative assessment of the reproduced system on the selected sequence.

An additional parameter sensitivity study investigated the effect of changing the voxel size from the baseline value of 0.6 m to 0.4 m and 0.8 m. On the first 1,000 frames, the 0.8 m configuration achieved the lowest ATE RMSE among the tested configurations, while the RPE results remained nearly unchanged. This demonstrates that parameter selection can affect trajectory performance and processing speed.

The study also highlighted practical limitations, including the absence of IMU measurements and per-point timestamps in the available bag. Point-LIO was therefore reviewed and compared through its published results rather than experimentally reproduced using this dataset.

Overall, the assignment provided practical experience in understanding LiDAR odometry, reproducing a research implementation, visualizing estimated trajectories, evaluating odometry accuracy, and studying the influence of algorithm parameters.
