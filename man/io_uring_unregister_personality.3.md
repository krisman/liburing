.\" Copyright (C) 2025 Jens Axboe <axboe@kernel.dk>
.\"
.\" SPDX-License-Identifier: LGPL-2.0-or-later
.\"
---
date: January 18, 2025
footer: liburing-2.4
header: liburing Manual
section: 3
title: io_uring_unregister_personality
---

# NAME

io_uring_unregister_personality - unregister a personality from io_uring

# SYNOPSIS

    #include <liburing.h>

     int io_uring_unregister_personality(struct io_uring * ring , int  id );

# DESCRIPTION

The **io_uring_unregister_personality**(3) function unregisters a previously registered personality from the io_uring instance specified by *ring*. The *id* argument is the personality ID returned from a previous call to **io_uring_register_personality**(3).

After unregistering, the personality ID is no longer valid and must not be used in future submissions.

# RETURN VALUE

Returns 0 on success. On error, a negative errno value is returned.

# SEE ALSO

**io_uring_register_personality**(3), **io_uring_register**(2)
