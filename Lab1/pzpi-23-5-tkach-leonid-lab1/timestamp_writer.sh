#!/bin/bash
while true; do
  date "+%F %T" >> /root/devops_lab/logs/timestamp.log
  sleep 5
done
