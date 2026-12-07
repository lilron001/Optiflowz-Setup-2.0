# OptiFlow 2.0

OptiFlow is a Windows desktop traffic-management system that combines camera
feeds, computer vision, traffic-signal optimization, incident logging, and
Supabase-backed user and report workflows.

## Download and install

Download `Optiflowz-Setup-2.0.exe` from the repository's GitHub Releases page
and run it on a 64-bit Windows PC. The installer includes the Python runtime,
application dependencies, and the YOLO/DQN runtime model files. Python does
not need to be installed separately.

Release v2.0.1 also fixes windows being left translucent after a Windows DPI
scaling callback fails.

The setup offers a checked-by-default Desktop shortcut option and also creates
a Start menu shortcut. On first launch, choose where this PC should store
screenshots, report attachments, and local fallback records. Those local files
are not included in the installer or shared with other users.

## Features

- Four-lane traffic dashboard with North, South, East, and West views.
- Camera sources for local cameras, simulated traffic, remote RTSP streams,
  and user-selected video files.
- Live Video file picker for MP4, AVI, MOV, MKV, and WMV files; selected clips
  loop during playback.
- YOLO-based traffic detection and overlays, including vehicle and supported
  traffic-event classes from the bundled trained model.
- Deep Q-Learning traffic-signal control and emergency-vehicle priority.
- Violation and accident logging, screenshots, issue reports, and PDF
  attachments.
- User authentication and backend workflows through Supabase.
- Configurable display, detection, camera-source, and notification settings.
- First-run local data-folder selection, kept separate from the installed
  application directory.

## Database configuration

The public installer and source repository do not contain database
credentials. After installation, copy `.env.example` to `.env` in the
OptiFlow installation folder and enter your own Supabase URL and key:

```dotenv
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-supabase-key
```

Never commit or publish a real `.env` file. For a new Supabase project, use
[`unified_schema.sql`](unified_schema.sql) in the Supabase SQL Editor to
create the application tables.

## Phone camera streaming over Tailscale

Tailscale connects the PCs and phones but does not itself transport video.
The stream-host PC must run MediaMTX, and the phone's broadcasting app must
publish an RTMP stream to that host. OptiFlow reads the corresponding RTSP
stream.

The bundled source currently maps remote camera choices to Tailscale host
`100.84.85.45`. Group members need authorized access to the same Tailscale
network, and the stream-host PC and MediaMTX must remain online. MediaMTX and
Tailscale are separate prerequisites and are not installed by this setup.

## System requirements and notes

- 64-bit Windows.
- Internet access for Supabase-backed features.
- Tailscale and a reachable MediaMTX host for phone camera streams.
- CPU inference is included; performance depends on the PC and number of
  active feeds.

The installer contains the runtime model files but not personal screenshots,
local records, or database credentials.

## Build from source

Use Python 3.12, install `requirements.txt` and `requirements_dqn.txt`, install
PyInstaller and Inno Setup 6, then run `build.bat`. The resulting installer is
written to `dist\installer\Optiflowz-Setup-2.0.exe`. The public build excludes
`.env`; add database credentials only to a local `.env` file for your own
build, and never publish that file or an installer containing it.

## Main documentation

- [`SETUP_AND_INSTALLATION.md`](SETUP_AND_INSTALLATION.md)
- [`DATABASE_SETUP.md`](DATABASE_SETUP.md)
- [`unified_schema.sql`](unified_schema.sql)

## License

Proprietary. Public repository visibility does not grant permission to
redistribute or modify the software beyond the rights granted by its owner.
