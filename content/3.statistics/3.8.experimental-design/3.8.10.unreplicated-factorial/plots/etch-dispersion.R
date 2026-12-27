# Plasma etch 2^3 experiment: dispersion effects from log sample variances.
a <- matrix(c(-1, -1, -1,  550,  604,
               1, -1, -1,  669,  650,
              -1,  1, -1,  633,  601,
               1,  1, -1,  642,  635,
              -1, -1,  1, 1037, 1052,
               1, -1,  1,  749,  868,
              -1,  1,  1, 1075, 1063,
               1,  1,  1,  729,  860), byrow = TRUE, ncol = 5)
lnsi2 <- log(apply(a[, 4:5], 1, var))
A <- a[, 1]; B <- a[, 2]; C <- a[, 3]
Effect <- cbind(A, B, C, AB = A * B, AC = A * C, BC = B * C, ABC = A * B * C)
dispersion <- t(Effect) %*% lnsi2 / 4
res <- qqnorm(dispersion, main = "Dispersion effects")
text(res$x, res$y, labels = rownames(dispersion), pos = 4)
dispersion
