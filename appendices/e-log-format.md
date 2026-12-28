# E. Log Format

This is the proposed form of the four logs in chapter 18. Every line is one JSON object.

```json
{"code":"D2001","data":{"behind_ms":4200,"copy":4},"hash":"…",
 "level":"warning","log":"database","prev":"…","server":"s4",
 "t":1798329605000,"tx":null}
```

| Field | Meaning |
| --- | --- |
| t | UTC time in milliseconds |
| log | kernel, os, database or application |
| server | Short name of the server |
| level | info, warning, error or critical |
| code | K, O, D or A for the log, and four digits |
| tx | Transaction number, or null |
| data | Numbers and fixed words only |
| prev | Hash of the line before, in the same log on the same server |
| hash | SHA-256 of this line without the hash field, keys in order, no spaces |

## Suggested events

These 24 events are a good start. Version 0.1 of the software uses them. The level says how fast someone must look. Critical wakes a person at once. Error is for the same hour, warning for the same day. Info is only kept.

| Code | What happened | Level |
| --- | --- | --- |
| **Kernel** | | |
| K1001 | Disk is slow | Warning |
| K1002 | Memory error | Error |
| K1003 | Disk could not read or write | Critical |
| K1004 | Network card lost its link | Error |
| K1005 | Machine is too hot | Warning |
| K1006 | Machine started | Info |
| **OS** | | |
| O1001 | A program started again | Error |
| O1002 | The clock is wrong | Critical |
| O1003 | A person or program logged in | Info |
| O1004 | A login was refused | Warning |
| O1005 | A program file or setting changed | Warning |
| O1006 | Disk is 80% full | Warning |
| **Database** | | |
| D2001 | A copy is behind | Warning |
| D2002 | A hash does not match | Critical |
| D2003 | Debits and credits are not equal | Critical |
| D2004 | A new server leads the shard | Warning |
| D2005 | A hold is older than its limit | Error |
| D2006 | A checkpoint was signed | Info |
| **Application and interface** | | |
| A3001 | A request was refused | Info |
| A3002 | Answers are slow | Warning |
| A3003 | A signature is wrong | Warning |
| A3004 | The same transaction number came twice | Info |
| A3005 | One app sends too many requests | Warning |
| A3006 | The daily fee run did not finish | Error |

## More codes in the software

| Code | What happened |
| --- | --- |
| K1000, O1000 | Another message |
| K1007 | Out of memory |
| K1008 | A program crashed |
| K1009, O1009 | Another warning or error |
| D2007, D2008 | Database opened, closed |
| D2009 | An unconfirmed last write was set aside after a crash |
| D2010 | Writing to disk failed |
| D2011 | A checkpoint could not be written |
| D2012 | Saving a group took more than one second |
| D2013 | A stored line could not be read |
| D2017 | The leader can't reach enough copies and stops leading |
| D2018 | Groups that were never confirmed were removed from this copy |
| D2019 | The clock of this server or another one is wrong |
| D2020 | The leader's group gives a different result here, so this copy stops |
| D2021 | A copy has a different history and is left out |
| A3007, A3008 | Server started, stopped |
| A3009 | Demonstration mode is on |
| A3010 | A request could not be read |
| A3011 | The two fee servers do not agree |
| A3012 | An error inside the program |
| A3013 | The customer layer can't reach the core, so its orders wait |
| A3014 | The core refused a mark of the customer layer |
