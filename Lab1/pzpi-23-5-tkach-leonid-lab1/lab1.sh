#!/bin/bash
set -euo pipefail

mkdir -p ~/devops_lab/app ~/devops_lab/logs ~/devops_lab/config
cat > ~/devops_lab/config/app.conf << 'EOF'
ENVIRONMENT=production
PORT=8080
LOG_LEVEL=debug
MAX_CONNECTIONS=100
EOF

grep -E "debug|production" ~/devops_lab/config/app.conf
cp ~/devops_lab/config/app.conf ~/devops_lab/app/app.conf.bak
touch ~/devops_lab/logs/app.log
ln -sfn ~/devops_lab/logs/app.log ~/devops_lab/app.log

groupadd -f devops_team
id devuser >/dev/null 2>&1 || useradd -m -s /bin/bash -G devops_team devuser
chown -R devuser:devops_team ~/devops_lab
chmod 750 ~/devops_lab
chmod u=rwx,g=rx,o= ~/devops_lab
