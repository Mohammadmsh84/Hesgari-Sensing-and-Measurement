# Sensing and Measurement

**Repository owner:** Mohammad Mahdi Shamsaei  
**Student ID:** 402101996

This collection combines sensing coursework, an analog conditioning project for a piezoelectric vibration sensor, and a separate sEMG processing notebook. These are distinct workstreams: the piezoelectric LTspice project and the sEMG classifier do not use the same signal model or dataset.

## Contents

| Area | Files | Scope |
| --- | --- | --- |
| Coursework | `coursework/` | Measurement chains, instrumentation amplifiers, strain gauges, piezoelectric sensing, signal conditioning, and ADC interfacing |
| Analog project | `project/*.asc`, report sources, and presentation | Piezoelectric charge conversion, differential gain, filtering, noise, and ADC/DAC integration |
| Simulation evidence | Project circuit images and frequency/noise plots | Original supplied circuit-level results |
| sEMG notebook | `project/Hesgari-Project.ipynb` | Windowing, time-domain features, KNN, and LDA |
| Notebook figures | `project/notebook-results/` | Original saved spectral comparison and confusion matrices |
| Large waveform | `project/waveform-parts/` | Losslessly compressed parts of the large transient raw file |

## Piezoelectric conditioning project

The project studies vibration near the end of a robotic wrist movement. A piezoelectric sensor is represented by a charge/current source with its capacitive behavior, followed by a charge amplifier, an instrumentation amplifier, and frequency-selective stages. The supplied design discusses a 1 Hz high-pass stage, a low-pass stage, a 50 Hz rejection network, and buffering between stages. OP07 amplifiers are used in the circuit examples. ADC and DAC examples refer to LTC2311-16 and AD5671R devices.

The documented design example uses `50 pC/N` sensitivity and a `10 N` force change, giving `500 pC`. With a `100 nF` feedback capacitance, the ideal magnitude is `5 mV`; a gain of 50 yields `0.25 V` before later filtering. These are analytical design values. The saved frequency-response and noise screenshots are the evidence for the submitted simulation, not new measured hardware results.

Open the `.asc` files in LTspice and retain their relative locations. `Hesgari-Project.asc` and `Hesgari-Project-variant2.asc` preserve distinct supplied circuit revisions. Draft circuits and the ADC example are retained for comparison. Vendor-specific models must be available locally; model libraries not present in the archive have not been fabricated.

## sEMG notebook

The notebook samples two channels at 1000 Hz, applies signal conditioning and normalization, and uses 200 ms windows with a 10 ms hop. It extracts mean absolute value, RMS, and waveform length for each channel, producing six features per window. The supplied notebook compares KNN with `k=5` against LDA over 21 gesture/state labels.

The original stored results report **8.1% KNN accuracy** and **22.2% LDA accuracy**. The preserved confusion matrices show those saved results; the models were not retrained for this publication. Their performance should not be interpreted as a validated deployment result. The source notebook itself discusses timing alignment, class complexity, and signal variability as limitations.

Install Python with `numpy`, `scipy`, `pandas`, `matplotlib`, `seaborn`, `scikit-learn`, and `jupyter`. Open the notebook, provide the missing input as `emg-input.mat`, and inspect the expected variables in its loading cell. The raw sEMG dataset was not supplied in this archive, so a full rerun requires that external input. The filename in the loading cell has been generalized to avoid identifying other people.

## Restoring the large waveform

Run `python restore_waveform.py` inside `project/waveform-parts/`. The script concatenates the numbered parts, decompresses them, checks the SHA-256 digest, and writes the original waveform filename into the project directory. Ordinary `.raw` files elsewhere can be opened directly in LTspice.

## Visual overview

![Sensing and Measurement project evidence](project/MainCircuit.png)

## Browse the collection

- [coursework](coursework/README.md)
- [project](project/README.md)

Every directory has an English index and relevant image links. Figure directories provide complete inline galleries. Existing source reports retain their original technical language; the added repository documentation is English.

See [publication notes](PUBLICATION_NOTES.md) for source handling and validation.
