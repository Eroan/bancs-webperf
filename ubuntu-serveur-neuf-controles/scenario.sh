#!/bin/bash
export DEBIAN_FRONTEND=noninteractive; . /etc/os-release; echo "################ $PRETTY_NAME"
apt-get update -qq; apt-get install -y -qq openssh-server unattended-upgrades >/dev/null 2>&1; mkdir -p /run/sshd; ssh-keygen -A >/dev/null
lu() { sshd -T | grep -iE '^(passwordauthentication|permitrootlogin|kbdinteractiveauthentication)' | sort | paste -sd'|' -; }
echo "### 1. paquet : $(sshd -V 2>&1) ; $(lu)"
echo 'PasswordAuthentication yes' > /etc/ssh/sshd_config.d/50-cloud-init.conf; printf 'PasswordAuthentication no\nPermitRootLogin no\n' > /etc/ssh/sshd_config.d/99-durcissement.conf; echo "### 2. fragment 99- après un 50-cloud-init.conf qui dit yes (attendu : yes, première valeur retenue)"; sshd -t && lu
mv /etc/ssh/sshd_config.d/99-durcissement.conf /etc/ssh/sshd_config.d/10-durcissement.conf; echo "### 3. le même en 10- (attendu : no)"; sshd -t && lu
rm /etc/ssh/sshd_config.d/*; echo 'PasswordAuthentication no' >> /etc/ssh/sshd_config; echo 'PasswordAuthentication yes' > /etc/ssh/sshd_config.d/50-cloud-init.conf; echo "### 4. no en fin de sshd_config, yes dans le fragment (attendu : yes)"; lu
echo "### 5. mises à jour automatiques"; cat /etc/apt/apt.conf.d/20auto-upgrades 2>/dev/null || echo "20auto-upgrades absent"; apt-config dump | grep -E 'Unattended-Upgrade::(Allowed-Origins|Origins-Pattern|Automatic-Reboot)' ; unattended-upgrade --dry-run 2>&1 | tail -2; echo "sortie de l'essai à blanc : $?"
