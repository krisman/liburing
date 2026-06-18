.\" Copyright (C) 2022 Stefan Roesch <shr@fb.com>
.\"
.\" SPDX-License-Identifier: LGPL-2.0-or-later
.\"
---
date: January 25, 2022
footer: liburing-2.1
header: liburing Manual
section: 3
title: io_uring_sq_space_left
---

# NAME

io_uring_sq_space_left - free space in the SQ ring

# SYNOPSIS

    #include <liburing.h>

     unsigned io_uring_sq_space_left(const struct io_uring * ring );

# DESCRIPTION

The **io_uring_sq_space_left**(3) function returns how much space is left in the SQ ring belonging to the *ring* param.

# RETURN VALUE

Returns the number of availables entries in the SQ ring.

# SEE ALSO

**io_uring_sq_ready**(3)
