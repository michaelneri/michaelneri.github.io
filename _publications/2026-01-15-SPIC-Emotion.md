---
title: "Markerless emotion recognition from full-body movements for Social XR"
collection: publications
category: manuscripts
permalink: /publication/2026-01-15-SPIC-Emotion
excerpt: 'Recognising emotions from body language in videos from consumer cameras, without markers or special equipment, for social XR.'
date: 2026-01-15
venue: 'Signal Processing: Image Communication'
paperurl: 'https://doi.org/10.1016/j.image.2026.117489'
codeurl: 'https://github.com/michaelneri/emotion-recognition-human-movements'
image: /files/spic2026-overview.svg
image_alt: 'Pipeline: video frames with 17 detected joints, normalised 32x32 skeleton images over 120 frames, a 3D CNN, and four emotions (interest, happiness, boredom, disgust).'
citation: 'M. Neri, S. Baldoni, M. Carli and F. Battisti, "Markerless emotion recognition from full-body movements for Social XR," in Signal Processing: Image Communication, vol. 143, Art. no. 117489, 2026, doi: 10.1016/j.image.2026.117489.'
---

In this work, an emotion recognition system for enhancing social XR applications is presented. Although several techniques for emotion recognition have been proposed in the literature, they either require invasive and advanced equipment or exploit facial expressions, speech excerpts, physiological data, and text. In this contribution, on the contrary, an approach for markerless emotion classification through body language is designed. More specifically, human movements are analyzed over time by extracting the skeleton joints in videos acquired by consumer cameras. A normalization procedure has been introduced to provide a depth-independent skeleton representation without distorting the skeleton shape. The performance of the proposed method have been assessed using a dataset of videos recorded from multiple points of view. An ad-hoc learning-based emotion classifier has been trained to recognize four emotions (happiness, boredom, interest, and disgust) achieving an average accuracy of 72.5%. 

The pre-processed dataset, code and a demo with pre-trained models are available on [GitHub](https://github.com/michaelneri/emotion-recognition-human-movements).
