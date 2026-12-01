---
title: "Projects"
permalink: /projects/
author_profile: true
---

Selected projects outside my papers. For research papers, see [Publications](/publications/).

## Machine Learning and Security Projects

### TANGO: Translation-Based Data Augmentation for Low-Resource NLP
*Course project, [CSCE 638: Natural Language Processing: Foundation and Techniques](https://khhuang.me/CSCE638-S25/), Spring 2025*

- Performed large-scale data augmentation (**7.8M sentences across 65 languages**) for low-resource NLP and validated output quality with human evaluation studies.
- Designed a prompt-based LLM evaluation framework (Llama-3.2-1B) that measures semantic preservation, error severity, and lexical diversity of augmented text.

### Adversarial ML: Malware Detection and Evasion
*Course project, CSCE 689: ML-Based Cyber Defenses*

- Built malware classifiers under strict resource limits (≤1 GB RAM, ≤5 s per query).
- Developed evasive malware binaries to bypass detection and test the robustness of defense models.
- Explored both black-box and white-box attack and defense strategies.
- [GitHub repository](https://github.com/gnat-n/-ml-based-malware-defender-and-attack)

### Improving CLIP Training
*Course project, CSCE 636: Deep Learning*

- Compared five contrastive losses (CLIP, SogCLR, CyCLIP, VICReg, OnlineCLR) with three optimizers (AdamW, SGD, Adam), training on a 100k subset of CC3M and evaluating on MSCOCO and ImageNet.
- **CyCLIP with AdamW** gave the best average performance (16.9%).

### Software Security: Exploitation and Defense
- Implemented attack chains against vulnerable C and C++ programs: buffer overflow, return-oriented programming (ROP), and format-string attacks.
- Implemented runtime defenses: bounds checking, control-flow integrity (CFI), and software fault isolation (SFI).
- Found vulnerabilities with fuzzing and symbolic execution, and reverse-engineered malware samples.

### Other Machine Learning Projects
- **Robust classification on PneumoniaMNIST:** trained ResNet18 variants with AUROC/AUPRC-optimized losses (LibAUC) and data augmentation, comparing 12 setups for robustness and generalization.
- **ResNet ablations on CIFAR-10:** wrote a data loader without torchvision and trained ResNet18 with and without residual connections and batch normalization to measure each component's effect on convergence and accuracy.
- **NLP models (CSCE 638 coursework, Spring 2025):** byte-pair encoding, sinusoidal positional encodings, CNN and fine-tuned BERT classifiers on Yelp reviews, and an LSTM encoder–decoder with attention on Quora Question Pairs.

## Earlier Projects

### Hall Management System
- Desktop (Java Swing) and web (Laravel, MySQL) system for managing a university residence-hall office.
- **2nd Runner-up**, Software Project Show, International Conference on Networking, Systems, and Security (NSysS), 2016.
