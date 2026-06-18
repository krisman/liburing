.\" Copyright (C) 2021 Stefan Roesch <shr@fb.com>
.\"
.\" SPDX-License-Identifier: LGPL-2.0-or-later
.\"
---
date: November 15, 2021
footer: liburing-2.1
header: liburing Manual
section: 3
title: io_uring_unregister_files
---

# NAME

io_uring_unregister_files - unregister file descriptors

# SYNOPSIS

    #include <liburing.h>

     int io_uring_unregister_files(struct io_uring * ring );

# DESCRIPTION

The **io_uring_unregister_files**(3) function unregisters the file descriptors previously registered to the *ring*.

# RETURN VALUE

On success **io_uring_unregister_files**(3) returns 0. On failure it returns **-errno**.

# SEE ALSO

**io_uring_register_files**(3)
