.\" Copyright (C) 2022 Stefan Roesch <shr@fb.com>
.\"
.\" SPDX-License-Identifier: LGPL-2.0-or-later
.\"
---
date: January 25, 2022
footer: liburing-2.1
header: liburing Manual
section: 3
title: io_uring_opcode_supported
---

# NAME

io_uring_opcode_supported - is op code supported?

# SYNOPSIS

    #include <liburing.h>

     int io_uring_opcode_supported(struct io_uring_probe * probe ,
                                   int  opcode );

# DESCRIPTION

The function **io_uring_opcode_supported**(3) allows the caller to determine if the passed in *opcode* belonging to the *probe* param is supported. An instance of the io_uring_probe instance can be obtained by calling the function **io_uring_get_probe**(3).

# RETURN VALUE

On success it returns 1, otherwise it returns 0.

# SEE ALSO

**io_uring_get_probe**(3)
