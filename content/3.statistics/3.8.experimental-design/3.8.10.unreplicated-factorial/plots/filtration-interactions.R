# Filtration rate 2^4 experiment: interaction plots and reduced models.
plant <- expand.grid(A = c(-1, 1), B = c(-1, 1), C = c(-1, 1), D = c(-1, 1))
plant$rate <- c(45, 71, 48, 65, 68, 60, 80, 65, 43, 100, 45, 104, 75, 86, 70, 96)
par(mfrow = c(1, 2))
with(plant, interaction.plot(A, C, rate, ylab = "mean filtration rate"))
with(plant, interaction.plot(A, D, rate, ylab = "mean filtration rate"))
summary(aov(rate ~ A * C * D, data = plant))
summary(lm(rate ~ A + C + D + A:C + A:D, data = plant))
