# Wildlife Animal Classifier

Analyze video frames with MegaDetector and display detected animals, people, and vehicles.

*In progress:* Verify type of animal and rename video files based on the findings. Organize video files into folders based on the determined subject on the videos.

## Requirements

- Python 3.14


## Set up

To clone the repository:

```powershell
git clone https://github.com/NoelVar/wildlife-animal-classifier.git
cd wildlife-animal-classifier
```

To update an existing clone, open PowerShell in the repository folder and pull the latest changes:

```powershell
git pull
```

## Create the environment and install dependencies

Run these commands from the repository root:

```powershell
python -m venv .venv # ensure that the venv is using py 3.14
```

```powershell
# WINDOWS
myfirstproject\Scripts\activate
```

```powershell
# LINUX/MAC
source myfirstproject/bin/activate
```

After activating the environment install the required packages from the provided txt file:

```powershell
# WINDOWS
(myfirstproject) C:\Users\Your Name> pip install -r requirements.txt
```


```powershell
# LINUX/MAC
(myfirstproject) ... $ pip install -r requirements.txt
```

## Run the video analyzer

The script uses `videos\IMG_0017.MP4` by default, relative to the repository root. Make sure that video exists, or update `VIDEO_PATH` in `src\scripts\video_analiser.py` to point to a video in the `videos` folder.

From the repository root, run:

```powershell
# WINDOWS
(myfirstproject) C:\Users\Your Name> py .\src\scripts\video_analiser.py
```

```powershell
# LINUX/MAC
(myfirstproject) ... $ python .\src\scripts\video_analiser.py
```

Press `q` in the OpenCV preview window to stop playback.