# 1. for Ubuntu (WSL)
## 1.1. Install WSL and Ubuntu
1. Open PowerShell as Administrator.
2. Install WSL and Ubuntu.

```PowerShell
wsl --install -d Ubuntu
```

* If not working the prompt, active '제어판-프로그램-Windows 기능 켜기/끄기-Linux용 Windows 하위 시스템&가상 머신 플랫폼'. Then, install Ubuntu from MS store.

## 1.2. Prepare Ubuntu
1. Open Ubuntu terminal.
2. Refresh the package index.

```Bash
sudo apt update
sudo apt update -y
sudo apt install -y wget ca-certificates
```

## 1.3. Install Anaconda
1. Visit "https://repo.anaconda.com/archive" and check the latest anaconda version (e.g., Anaconda3-2026.07-1-Linux-x86_64.sh).
2. Download and install the latest version.

```Bash
wget https://repo.anaconda.com/archive/Anaconda3-{VERSION}-Linux-x86_64.sh
sudo bash Anaconda3-{VERSION}-Linux-x86_64.sh
```

* Installation directory = /home/{USER}/anaconda3

3. Close the Ubuntu terminal.
4. Open the .bashrc file.
5. Add the following line and save the file.

export PATH=$PATH:/home/{USER}/anaconda3/bin

6. Reopen the Ubuntu terminal and run the following command.

```Bash
conda init
```

## 1.4. Install packages

```Bash
sudo apt install python3-pip python3-venv

conda create -n plasmid python pip
conda activate plasmid
pip install dna_features_viewer
conda deactivate
```

# 2. for mac
## 2.1. Install Anaconda
1. Access "https://www.anaconda.com/download/success?reg=skipped".
2. Download "64-bit (Apple silicon) graphical installer" at "Anaconda Distribution" section.
3. Install the file.

## 2.2. Install packages
```Bash
conda create -n plasmid python pip
conda activate plasmid
pip install dna_features_viewer
conda deactivate
```
