.\" Copyright (C) 2025 Jens Axboe <axboe@kernel.dk>
.\"
.\" SPDX-License-Identifier: LGPL-2.0-or-later
.\"
---
date: January 18, 2025
footer: liburing-2.11
header: liburing Manual
section: 3
title: io_uring_memory_size_params
---

# NAME

io_uring_memory_size_params - get memory size needed for a ring with params

# SYNOPSIS

    #include <liburing.h>

     ssize_t io_uring_memory_size_params(unsigned  entries , struct io_uring_params * p );

# DESCRIPTION

The **io_uring_memory_size_params**(3) function returns the total memory size needed for an io_uring ring with *entries* entries and the parameters specified in *p*.

This is useful for applications that want to pre-allocate memory for a ring or want to know the memory footprint before creating a ring.

This function provides more control than **io_uring_memory_size**(3) by allowing the caller to specify full ring parameters including CQ size via *p-\>cq_entries* when **IORING_SETUP_CQSIZE** is set in *p-\>flags*.

# RETURN VALUE

Returns the required memory size in bytes on success, or a negative errno value on error.

**-EINVAL**

: Invalid entries value (0 or too large without IORING_SETUP_CLAMP).

# SEE ALSO

**io_uring_memory_size**(3), **io_uring_mlock_size_params**(3), **io_uring_queue_init_params**(3)
