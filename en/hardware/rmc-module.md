# RMC Module

RMC Module is a wired sensor module. Its millimetre-wave radar, stereo microphone and optional camera give an application access to movement, sound and images. The radar can pick up small movements without a wearable sensor.

![Front of RMC Module showing the sensors and status lights](../../assets/rmc-front.png)

## How radar picks up breathing

Your chest moves slightly as you breathe. Radar receives the reflected signal. The inference service estimates breathing rate from changes across successive echoes. Face the sensor toward the chest and keep still to reduce motion from other sources.

```mermaid
flowchart LR
%% Motion changes successive echoes. Inference estimates a rate.
    C["Chest motion"] --> E["Echo changes"]
    E --> R["Inference"]
    R --> B["Breaths/min"]
    classDef input fill:#E2EFFA,stroke:#36B6FF,color:#1A1E29
    class C,E input
    style R fill:#1F48D2,stroke:#1F48D2,color:#FFFFFF
    style B fill:#51F4A6,stroke:#1A1E29,color:#1A1E29
```

## Connect and collect data

Connect USB1 to the computer with a data cable. USB2 is the computer's USB hub expansion port. Use a separate power supply for high-power accessories.

![Back of RMC Module showing USB1, USB2 and the left microphone](../../assets/rmc-back.png)

Add the module in Devices (设备) in EmoraOS Dev Kit Manager and open its card. Under Diagnostics (诊断), choose the radar, microphone or camera check you need.

![Hardware checks on the Diagnostics tab](../../assets/diagnostics-104.png)

On the Data tab (数据), choose the input or inference results and start acquisition. Watch the frame count to confirm that data is arriving. Launching a radar demo from RMC Studio starts or reuses acquisition. Stop acquisition when you finish.

![Acquisition controls and waveform area on the Data tab](../../assets/data-104.png)

Open Update (更新) and choose Read version (读取版本) to check the installed firmware.

![Read version on the Update tab](../../assets/update-104.png)

## Position the module and read the indicators

For the heart and breathing rate demo, face the front of the module towards your chest. Sit about 0.5–1 m away and keep still. A slowly pulsing white light means the radar is idle or starting. A steady white light means it is ready. To check that frames are arriving, look at the frame count in the Data tab.

If the white light goes out and the red light flashes in groups, count the flashes between long pauses. One points to the camera power supply, two to USB2 power and four to the main board.

## Sensor orientation

The radar faces forward (+X). Left is +Y and up is +Z, using the same axes as the RMC Studio point cloud. The two microphones are 31 mm apart. USB audio provides two 16-bit channels at 48 kHz. The camera shown provides 1280 × 720 at 30 fps, with a 65° diagonal field of view, a 4.2 mm focal length, an F2.2 aperture and a focus range from 30 cm to infinity.

Open [RMC Studio](../demos/rmc-studio.md) for point clouds, heart and breathing rate estimates or stereo sound direction.

---

Handbook 1.0 · 2026-12-15 · JBY
