# Python and Napari Training

Training materials for python/napari workshops

### Instructions to attendees:

There is a mixture of Python experience among the attendees. In order to plan a training session that I hope everyone will benefit from, before the session please can you:
- Everyone: Download the zip folder (make sure you know where you've saved it)
- Beginner Python users: I recommend [installing Anaconda](https://www.anaconda.com/download/success?reg=skipped&path=distribution). After installing please follow the step by step instructions in [Python-Napari-Setup.pdf](Python-Napari-Setup.pdf). If you do not see the napari window at then end, or if you have any other issues, please email me so I can help!
- Experienced Python users: Create and activate a virtual environment with Python 3.12. Install these packages in the environment:
  - **napari** (including its optional components): `python -m pip install "napari[all]"`
  - **Matplotlib**: `python -m pip install matplotlib`
  - **Jupyter Notebook** (optional, if you want to use notebooks): `python -m pip install notebook`

Check the napari installation instructions for your operating system if you have any issues. You can use your preferred IDE instead of Jupyter. After installing the packages, run `SetupCheck.py` or `SetupCheck.ipynb` from the extracted folder to check your setup. You should get a histogram plot and then a napari window that opens and looks like the picture SetupCheck.png. If you do not, please email me so I can help! 

There is limited time to troubleshoot the setup during the training session, you can still attend the training, but will not be able to follow along with the coding. You are welcome to use your own images during the training session if they are in .tif format.

To learn more about image analysis with python, take a look at:
- [Neubais bioimage analysis with python course](https://github.com/guiwitz/neubias_academy_biapy)
- [Data carpentry's image processing with python course](https://datacarpentry.github.io/image-processing/index.html)

## Image Data
The image data used is from the LMRG Image Analysis Study - nuclei datasets: https://doi.org/10.5281/zenodo.6560759

## AI Declaration
Github Copilot using models GPT-6 Luna and GPT-6.1 Terra was used to debug and review the training materials. The authors reviewed and adapted the suggestions made.
