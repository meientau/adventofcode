#!/bin/bash

expression=$(sort|uniq -c|sort -n|head -3|awk '{ print $2 }'|tr '\n' '*')
expression=${expression%\*}
bc <<<$expression
