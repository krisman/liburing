.\" Copyright (C) 2022 Stefan Roesch <shr@devkernel.io>
.\"
.\" SPDX-License-Identifier: LGPL-2.0-or-later
.\"
---
date: November 16, 2022
footer: liburing-2.4
header: liburing Manual
section: 3
title: io_uring_unregister_napi
---

# NAME

io_uring_unregister_napi - unregister NAPI busy poll settings

# SYNOPSIS

    #include <liburing.h>

     int io_uring_unregister_napi(struct io_uring * ring ,
                                  struct io_uring_napi * napi)

# DESCRIPTION

The **io_uring_unregister_napi**(3) function unregisters the NAPI busy poll settings for subsequent operations.

# RETURN VALUE

On success **io_uring_unregister_napi**(3) return 0. On failure they return **-errno**. It also updates the napi structure with the current values.
