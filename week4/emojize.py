#!/usr/bin/env python
# coding=utf-8
import emoji

temp = input("Input: ")
converted = emoji.emojize(temp,language='alias')
print("Output:", converted)
