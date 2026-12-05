#!/bin/bash

expression=$(sort|uniq -c|sort -rn|head -3|awk '{ print $2 }'|tr '\n' '*')
expression=${expression%\*}
bc <<<$expression
