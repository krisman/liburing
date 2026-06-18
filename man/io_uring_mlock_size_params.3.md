.\" Copyright (C) 2025 Jens Axboe <axboe@kernel.dk>
.\"
.\" SPDX-License-Identifier: LGPL-2.0-or-later
.\"
---
date: January 18, 2025
footer: liburing-2.4
header: liburing Manual
section: 3
title: io_uring_mlock_size_params
---

# NAME

io_uring_mlock_size_params - get required memlock size for a ring with params

# SYNOPSIS

    #include <liburing.h>

     ssize_t io_uring_mlock_size_params(unsigned  entries , struct io_uring_params * p );

# DESCRIPTION

The **io_uring_mlock_size_params**(3) function returns the required **RLIMIT_MEMLOCK** memory size for an io_uring ring with *entries* entries and the parameters specified in *p*.

On newer kernels (5.12+), io_uring no longer requires any memlock memory and this function will return 0. On older kernels (5.11 and prior), this returns the required memory so that the caller can ensure that enough **RLIMIT_MEMLOCK** space is available before setting up a ring.

This function provides more control than **io_uring_mlock_size**(3) by allowing the caller to specify full ring parameters including CQ size via *p-\>cq_entries* when **IORING_SETUP_CQSIZE** is set in *p-\>flags*.

# RETURN VALUE

Returns the required memlock size in bytes on success, 0 if no memlock is needed, or a negative errno value on error.

# SEE ALSO

**io_uring_mlock_size**(3), **io_uring_memory_size_params**(3), **io_uring_queue_init_params**(3), **getrlimit**(2)
