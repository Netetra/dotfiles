#!/bin/bash

pacman -Qeq | tee ./pacman.packages
flatpak list --app --columns=application | tee ./flatpak.packages
