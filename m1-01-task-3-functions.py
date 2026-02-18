{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 21,
   "id": "0065aa78-7883-4b71-8606-9a0847876041",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[1.0, 2.0, 3.0, 4.0, 5.0]\n"
     ]
    }
   ],
   "source": [
    "def lower_strip(a):\n",
    "    b = []\n",
    "    for x in a:\n",
    "        if x.isdigit() == True:\n",
    "            x = float(x)\n",
    "            b.append(x)\n",
    "        else:\n",
    "            return \"None\"\n",
    "    return b  \n",
    "a = [\"1\",\"2\",\"3\",\"4\",\"5\"]\n",
    "print(lower_strip(a))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 22,
   "id": "aa95bf2e-5cc6-40a4-96d8-ad95fe4f47df",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "['a', 'b', 'c', 'd', 'e']\n"
     ]
    }
   ],
   "source": [
    "def lower_strip(a):\n",
    "    b = []\n",
    "    for x in a:\n",
    "        c = x.lower().strip()\n",
    "        b.append(c)\n",
    "    return b  \n",
    "\n",
    "a = [\"A \",\"B \",\"C \",\" D \",\" E\"]\n",
    "print(lower_strip(a))"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
