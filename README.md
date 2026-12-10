# Drone-Splat
Monorepo for the "indoor drone-based gaussian splatting" project. Part of the "Medientechnologie Master" winter semester 26/27.
# Component Diagram
```
                                                                                                                                                     
  Drone - Onboard Computer (Pi)                                              Server                                                                  
 ┌─────────────────────────────────────────┐                                ┌──────────────────────────────────────────────────────────────────────┐ 
 │ - SLAM                                  │ images                         │ Backend:                                                             │ 
 │   - read intertia sensors               ├───────────────────────────────►│  - Realtime pointcloud generation                                    │ 
 │   - use SIFT or XFeat for features      │                                │    - possibly use SLAM data (features, etc.)                         │ 
 │ - Navigation                            │                                │    - provide pointcloud data for frontend                            │ 
 │   - read LIDAR sensors                  │                                │  - Offline gaussian splat generation                                 │ 
 │   - use SLAM data for room mapping      │                                │    - once finished use pointcloud and images for gaussian splatting  │ 
 │   - pathfinding based on above data     │                                │    - provide splats for frontend                                     │ 
 │ - Communication                         │                                │                                                                      │ 
 │   - post SLAM data to server            │ SLAM data                      │ Frontend:                                                            │ 
 │   - post images to server               ├───────────────────────────────►│  - web app for viewing pointcloud and splats                         │ 
 │   - post nav data                       │                                │  - pointclouds are streamed and updated in (near) real time          │ 
 │   - (optional) recieve nav data         ├───────────────────────────────►│  - display flight status                                             │ 
 │                                         │ Flight parameters/Nav data     │                                                                      │ 
 └─────────────────────────────────────────┘                                └──────────────────────────┬───────────────────────────────────────────┘ 
                                                                                                       │                                             
                                                                                                       │                                             
                                                                                                       │                                             
                                                                                                       │                                             
                                                                                                       │Frontend access                              
                                                                                                       │                                             
                                                                                                       │                                             
                                                                                                       │                                             
                                     User                                                              │                                             
                                    ┌─────────────────────────────────────────────────────┐            │                                             
                                    │ Frontend:                                           │            │                                             
                                    │  - Access to frontend                               │            │                                             
                                    │                                                     │◄───────────┘                                             
                                    │                                                     │                                                          
                                    │ (Optional) Nav Control:                             │                                                          
                                    │  - overwrite onboard naviagtion for testing         │                                                          
                                    │                                                     │                                                          
                                    └─────────────────────────────────────────────────────┘                                                          
```
